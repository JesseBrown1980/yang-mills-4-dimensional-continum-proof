#![forbid(unsafe_code)]

fn trunc40(bits: u64) -> Option<i128> {
    let exponent = (bits >> 52) & 2047;
    if exponent > 1034 { return None; }
    let mantissa = (bits & ((1u64 << 52) - 1)) | if exponent == 0 { 0 } else { 1u64 << 52 };
    let shift = if exponent == 0 { 1034 } else { 1035 - exponent };
    let q = if shift >= 64 { 0 } else { i128::from(mantissa >> shift) };
    Some(if bits >> 63 == 0 { q } else { -q })
}

// A is the exact Hermitian part of the stored binary64 array. Quantize
// components at 2^40, hence symmetrized numerator denominator 2^41.
// L has denominator 2^24. The residual numerator uses denominator 2^48.
// The final 512*n deduction bounds the omitted quantization error.
fn modulus(x: i128, y: i128) -> Option<i128> {
    let a = x.unsigned_abs();
    let b = y.unsigned_abs();
    let s = a.checked_mul(a)?.checked_add(b.checked_mul(b)?)?;
    let mut lo = 0u128;
    let mut hi = 1u128 << 64;
    while hi-lo > 1 {
        let m = lo + (hi-lo)/2;
        if m <= s/m { lo=m; } else { hi=m; }
    }
    i128::try_from(lo + u128::from(lo*lo != s)).ok()
}

fn floor_mode(n: usize, br: &[u64], bi: &[u64], lr: &[i128], li: &[i128], tight: bool) -> Option<i128> {
    let size = n.checked_mul(n)?;
    if n == 0 || [br.len(), bi.len(), lr.len(), li.len()].iter().any(|&s| s != size) { return None; }
    let re: Vec<i128> = br.iter().map(|&v| trunc40(v)).collect::<Option<_>>()?;
    let im: Vec<i128> = bi.iter().map(|&v| trunc40(v)).collect::<Option<_>>()?;
    for i in 0..n {
        for j in i+1..n {
            if lr[i*n+j] != 0 || li[i*n+j] != 0 { return None; }
        }
    }
    let mut diag = vec![0i128; n];
    let mut off = vec![0i128; n];
    for i in 0..n {
        for j in 0..=i {
            let ij = i*n+j;
            let ji = j*n+i;
            let ar = re[ij].checked_add(re[ji])?.checked_mul(128)?;
            let ai = im[ij].checked_sub(im[ji])?.checked_mul(128)?;
            let mut gr = 0i128;
            let mut gi = 0i128;
            for k in 0..=j {
                let (a,b,c,d) = (lr[i*n+k], li[i*n+k], lr[j*n+k], li[j*n+k]);
                gr = gr.checked_add(a.checked_mul(c)?)?.checked_add(b.checked_mul(d)?)?;
                gi = gi.checked_add(b.checked_mul(c)?)?.checked_sub(a.checked_mul(d)?)?;
            }
            let x = ar.checked_sub(gr)?;
            let y = ai.checked_sub(gi)?;
            if i == j {
                if y != 0 { return None; }
                diag[i] = x;
            } else {
                let v = if tight { modulus(x,y)? } else { x.checked_abs()?.checked_add(y.checked_abs()?)? };
                off[i] = off[i].checked_add(v)?;
                off[j] = off[j].checked_add(v)?;
            }
        }
    }
    let mut lower = i128::MAX;
    for (d,o) in diag.into_iter().zip(off) {
        lower = lower.min(d.checked_sub(o)?);
    }
    lower.checked_sub(i128::try_from(n).ok()?.checked_mul(512)?)
}

fn floor(n: usize, br: &[u64], bi: &[u64], lr: &[i128], li: &[i128]) -> Option<i128> {
    floor_mode(n,br,bi,lr,li,false)
}

// Replay format: magic, dimension, four row-major 64-bit arrays,
// claimed signed 128-bit floor numerator at denominator 2^48.
fn replay_bytes(bytes: &[u8]) -> Option<(usize,i128)> {
    let magic = bytes.get(..8)?;
    let tight = if magic == b"YM4FLR95" { false } else if magic == b"YM4FLR96" { true } else { return None; };
    let n = usize::try_from(u64::from_le_bytes(bytes.get(8..16)?.try_into().ok()?)).ok()?;
    if n == 0 || n > 1272 { return None; }
    let size = n.checked_mul(n)?;
    let len = size.checked_mul(32)?.checked_add(32)?;
    if bytes.len() != len { return None; }
    let mut words = bytes.get(16..len-16)?.chunks_exact(8).map(|c| u64::from_le_bytes(c.try_into().unwrap()));
    let br: Vec<u64> = words.by_ref().take(size).collect();
    let bi: Vec<u64> = words.by_ref().take(size).collect();
    let lr: Vec<i128> = words.by_ref().take(size).map(|x| i128::from(i64::from_le_bytes(x.to_le_bytes()))).collect();
    let li: Vec<i128> = words.by_ref().take(size).map(|x| i128::from(i64::from_le_bytes(x.to_le_bytes()))).collect();
    if words.next().is_some() { return None; }
    let claimed = i128::from_le_bytes(bytes.get(len-16..)?.try_into().ok()?);
    let actual = floor_mode(n,&br,&bi,&lr,&li,tight)?;
    if actual != claimed { return None; }
    Some((n,actual))
}

fn fixture(n: usize) -> Vec<u8> {
    let mut b = b"YM4FLR95".to_vec();
    b.extend_from_slice(&u64::try_from(n).unwrap().to_le_bytes());
    // Singular identity with a null last row; exact factor.
    for a in 0..4 {
        for i in 0..n {
            for j in 0..n {
                let v = if i==j && i+1<n {
                    match a { 0 => 0x3ff0_0000_0000_0000u64, 2 => 1u64 << 24, _ => 0 }
                } else { 0 };
                b.extend_from_slice(&v.to_le_bytes());
            }
        }
    }
    b.extend_from_slice(&(-512*i128::try_from(n).unwrap()).to_le_bytes());
    b
}

// Encode an exactly representable signed numerator divided by 64.
fn dyadic64(v: i64) -> u64 {
    if v == 0 { return 0; }
    let mag = v.unsigned_abs();
    let k = 63-mag.leading_zeros();
    assert!(k <= 52);
    let exp = u64::from(1023+k-6);
    let sign = if v<0 { 1u64<<63 } else { 0 };
    sign | (exp<<52) | ((mag<<(52-k)) & ((1u64<<52)-1))
}

fn complex_fixture(n: usize, tight: bool) -> Vec<u8> {
    assert!(n>=2);
    let size=n*n;
    let mut data=[vec![0u64;size],vec![0u64;size],vec![0u64;size],vec![0u64;size]];
    for i in 0..n-1 {
        data[0][i*n+i]=dyadic64(if i==0 {64} else {66});
        data[2][i*n+i]=1<<24;
        if i>0 {
            data[0][i*n+i-1]=dyadic64(8);
            data[0][(i-1)*n+i]=dyadic64(8);
            data[1][i*n+i-1]=dyadic64(8);
            data[1][(i-1)*n+i]=dyadic64(-8);
            data[2][i*n+i-1]=1<<21;
            data[3][i*n+i-1]=1<<21;
        }
    }
    data[0][n-1]=dyadic64(3);
    data[0][(n-1)*n]=dyadic64(3);
    data[1][n-1]=dyadic64(-4);
    data[1][(n-1)*n]=dyadic64(4);
    let mut bytes=if tight { b"YM4FLR96".to_vec() } else { b"YM4FLR95".to_vec() };
    bytes.extend_from_slice(&u64::try_from(n).unwrap().to_le_bytes());
    for array in data {
        for v in array { bytes.extend_from_slice(&v.to_le_bytes()); }
    }
    let claim=(if tight { -5i128 } else { -7i128 })*(1i128<<42)-512*i128::try_from(n).unwrap();
    bytes.extend_from_slice(&claim.to_le_bytes());
    bytes
}

fn main() {
    if let Some(path) = std::env::args_os().nth(1) {
        let bytes = std::fs::read(path).expect("read replay fixture");
        let (n,num) = replay_bytes(&bytes).expect("invalid floor certificate");
        println!("FULL_BLOCK|dimension={n}|numerator={num}|denominator=281474976710656|PASS");
        return;
    }
    let mut full = fixture(266);
    assert_eq!(replay_bytes(&full),Some((266,-136192)));
    assert_eq!(replay_bytes(&full[..full.len()-1]),None);
    let end = full.len()-1;
    full[end] ^= 1;
    assert_eq!(replay_bytes(&full),None);
    full[end] ^= 1;
    full[0] ^= 1;
    assert_eq!(replay_bytes(&full),None);
    println!("NATIVE_FULL|synthetic_dimension=266|malformed=3|PASS");
    assert_eq!(modulus(3,4),Some(5));
    assert_eq!(modulus(1,1),Some(2));
    assert_eq!(modulus(i128::MAX,i128::MAX),None);
    assert_eq!(replay_bytes(&complex_fixture(266,false)),Some((266,-30786325713920)));
    assert_eq!(replay_bytes(&complex_fixture(266,true)),Some((266,-21990232691712)));
    let mut wrong=complex_fixture(266,true);
    wrong[7]=b'5';
    assert_eq!(replay_bytes(&wrong),None);
    println!("NATIVE_TRIANGULAR|complex_dimension=266|legacy_num=-30786325713920|tight_num=-21990232691712|modulus_controls=3|mode_corruption=1|PASS");

    // Exact binary64 bit encodings of +1, -1, minimum subnormal and infinity.
    assert_eq!(trunc40(0x3ff0_0000_0000_0000), Some(1i128 << 40));
    assert_eq!(trunc40(0xbff0_0000_0000_0000), Some(-(1i128 << 40)));
    assert_eq!(trunc40(1), Some(0));
    assert_eq!(trunc40(0x7ff0_0000_0000_0000), None);
    for n in 1..=8usize {
        let zeros = vec![0; n*n];
        let mut br = vec![0; n*n];
        let mut lr = vec![0; n*n];
        for i in 0..n-1 {
            br[i*n+i] = 0x3ff0_0000_0000_0000;
            lr[i*n+i] = 1i128 << 24;
        }
        assert_eq!(floor(n, &br, &zeros, &lr, &vec![0; n*n]), Some(-512*i128::try_from(n).unwrap()));
    }
    assert_eq!(floor(1, &[0], &[0], &[i128::MAX], &[0]), None);
    assert_eq!(floor(1, &[0], &[], &[0], &[0]), None);
    assert_eq!(floor(2, &[0;4], &[0;4], &[0,1,0,0], &[0;4]), None);
    // Leading 4x4 principal submatrix of regenerated sweep two A3_0,
    // checkpoint 8aa9bb6a994864065524027f966c0b3977987b0163fddc6b1fba40c9be42622a.
    // A principal-submatrix control, not a lower floor for the full block.
    let br = [13799806291536052645,13785613270592049840,13785264445649476640,4544573668889653960,13785613270592049840,13799794361880342015,4544380574090247144,13786090083353985596,13785264445649476640,4544380574090247136,13799758369787479369,13787013134930067737,4544573668889653954,13786090083353985595,13787013134930067739,13799765132528369667];
    let bi = [0,13720560702862588550,4506265184154778728,4519005204693688930,4497188666007817622,13538524167317487616,4518775978881040152,4505916343257608088,13729637221009556712,13742148015735815702,13536131630015447040,4499858326665090940,13742377241548464530,13729288380112378912,13723230363519870394,13539518125828997120];
    let lr = [13192860,0,0,0,-21274,13193063,0,0,-20248,1341,13193731,0,1430,-23477,-27744,13193571];
    let li = [0,0,0,0,1,0,0,0,-4,-28,0,0,-29,-4,-1,0];
    assert_eq!(floor(4,&br,&bi,&lr,&li),Some(-176630002824105));
    println!("NATIVE_FLOOR|bit_controls=4|synthetic=8|malformed_or_overflow=3|actual_principal_submatrix=1|PASS");
    println!("SCOPE|native_integer_arithmetic_controls_only|full_production_PSD_OPEN");
}
