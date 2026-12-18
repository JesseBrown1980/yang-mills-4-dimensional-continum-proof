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
fn floor(n: usize, br: &[u64], bi: &[u64], lr: &[i128], li: &[i128]) -> Option<i128> {
    let size = n.checked_mul(n)?;
    if n == 0 || [br.len(), bi.len(), lr.len(), li.len()].iter().any(|&s| s != size) { return None; }
    let re: Vec<i128> = br.iter().map(|&v| trunc40(v)).collect::<Option<_>>()?;
    let im: Vec<i128> = bi.iter().map(|&v| trunc40(v)).collect::<Option<_>>()?;
    let mut lower = i128::MAX;
    for i in 0..n {
        let mut diagonal = 0i128;
        let mut off = 0i128;
        for j in 0..n {
            let ij = i*n+j;
            let ji = j*n+i;
            if i < j && (lr[ij] != 0 || li[ij] != 0) { return None; }
            let ar = re[ij].checked_add(re[ji])?.checked_mul(128)?;
            let ai = im[ij].checked_sub(im[ji])?.checked_mul(128)?;
            let mut gr = 0i128;
            let mut gi = 0i128;
            for k in 0..=i.min(j) {
                let (a,b,c,d) = (lr[i*n+k], li[i*n+k], lr[j*n+k], li[j*n+k]);
                gr = gr.checked_add(a.checked_mul(c)?)?.checked_add(b.checked_mul(d)?)?;
                gi = gi.checked_add(b.checked_mul(c)?)?.checked_sub(a.checked_mul(d)?)?;
            }
            let x = ar.checked_sub(gr)?;
            let y = ai.checked_sub(gi)?;
            if i == j {
                if y != 0 { return None; }
                diagonal = x;
            } else {
                off = off.checked_add(x.checked_abs()?)?.checked_add(y.checked_abs()?)?;
            }
        }
        lower = lower.min(diagonal.checked_sub(off)?);
    }
    lower.checked_sub(i128::try_from(n).ok()?.checked_mul(512)?)
}

// Replay format: magic, dimension, four row-major 64-bit arrays,
// claimed signed 128-bit floor numerator at denominator 2^48.
fn replay_bytes(bytes: &[u8]) -> Option<(usize,i128)> {
    if bytes.get(..8)? != b"YM4FLR95" { return None; }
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
    let actual = floor(n,&br,&bi,&lr,&li)?;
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
