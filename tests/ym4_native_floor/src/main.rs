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
            for k in 0..n {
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

fn main() {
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
