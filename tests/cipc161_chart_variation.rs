//! CIPC161 conditional chart variation constants and exact stationarity gate.
#![forbid(unsafe_code)]

const L: i128 = 2_700_000;

// All inputs use a common denominator; checked arithmetic rejects overflow.
fn gate(d: i128, a: i128, r: i128, e: i128, l: i128) -> Option<bool> {
    if d <= 0 || a < 0 || r <= 0 || e < 0 || l < 0 {
        return Some(false);
    }
    let ar = a.checked_add(r)?;
    if ar.checked_mul(1_000_000)? > d {
        return Some(false);
    }
    let m = d.checked_sub(320_i128.checked_mul(l)?.checked_mul(ar)?)?;
    if m <= 0 {
        return Some(false);
    }
    let g = 2_i128.checked_mul(e)?.checked_mul(d)?
        .checked_add(l.checked_mul(a)?.checked_mul(a)?)?;
    Some(160_i128.checked_mul(g)? < r.checked_mul(m)?)
}

fn require(ok: bool) {
    assert!(ok);
}

fn constants() {
    // CIPC155, CIPC158.
    let (kn, kd) = (2592_i128, 2303_i128);
    require(685 < 9 * 81);
    require(5 * 100 * kn < 6 * (100 * kd - 3 * kn));
    require(9 * 25 < 250);
    // Stereographic second and third derivative bounds, with |d'|<=1/200.
    let d = 200_i128;
    require(2 * (2 + d * d / 2) + 2 * d < 2 * d * d);
    require(2 * (6 + 3 * d * d) + 3 * (2 * d + d * d * d / 2) < 6 * d * d * d);
    // x derivative constants: common denominator 625.
    require(4 * 777 < 5 * 625);
    require(3429 < 6 * 625);
    require(23787 < 39 * 625);
    // normalization derivative bounds.
    require(625 + 3 + 50 < 2 * 625);
    require(3 * (15625 + 75) + 9 * 625 + 15 < 4 * 15625);
    require(6 * 16 + 2 * 25 < 10 * 16);
    require(39 * 64 + 6 * 5 * 6 * 16 + 4 * 125 < 92 * 64);
    // Link moments and plaquette aggregates.
    require(27 * 9 < 16 * 16);
    require(27 * 81 < 47 * 47);
    // (1+sqrt(27)*15/4)^2<21^2 follows from sqrt(27)*15/4<20.
    require(27 * 225 < 400 * 16);
    let b = 2 + 5 * 16 / 2 + 10 * 27 * 9;
    let c = 6 + 23 + 30 * 47 + 92 * 27 * 99;
    assert_eq!((b, c), (2472, 247355));
    let ab = 20 * 6 * b;
    let aaa = 20 * 24 * 21 * 21;
    let cs = 6 * c;
    let diag = cs + 3 * ab + aaa;
    assert_eq!((ab, aaa, cs, diag), (296640, 211680, 1484130, 2585730));
    require(5 * diag < 3 * 4_400_000);
    let small_num = 90 * (ab + aaa) + diag;
    assert_eq!(small_num, 30 * 1_611_151);
    require(5 * small_num < 90 * L);
}

fn controls() {
    let d = 2 * 640 * 640 * L;
    assert_eq!(d, 2_211_840_000_000);
    assert_eq!(gate(d, 0, 1280, 1, L), Some(true));
    assert_eq!(gate(d, 0, 1280, 2, L), Some(false)); // equality
    assert_eq!(gate(d, 0, 1280, 3, L), Some(false));
    assert_eq!(gate(d, 0, 1280, -1, L), Some(false));
    assert_eq!(gate(d, 0, 2_500_000, 0, L), Some(false)); // domain
    assert_eq!(gate(d, 0, 2560, 0, L), Some(false)); // zero curvature
    assert_eq!(gate(i128::MAX, 0, i128::MAX, 0, L), None);
    // Nonzero candidate with L=0, strict positive and equality controls.
    assert_eq!(gate(640_000_000, 100, 320, 0, 0), Some(true));
    assert_eq!(gate(640_000_000, 100, 320, 1, 0), Some(false));
    let threshold_den = 640 * 640 * L;
    assert_eq!(threshold_den, 1_105_920_000_000);
    assert!(17_408_967_i128 * threshold_den > 17_000_000_i128 * (1_i128 << 40));
}

fn main() {
    constants();
    controls();
    println!("CIPC161_VARIATION|analytic_L=4400000|admissible_L=2700000|conditional=YES|PASS");
    println!("CIPC161_GATE|radius=1/1728000000|residual_strict_upper=1/1105920000000|original_gate=OPEN|controls=9|PASS");
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn rational_constants() {
        constants();
    }
    #[test]
    fn strict_gate_controls() {
        controls();
    }
}
