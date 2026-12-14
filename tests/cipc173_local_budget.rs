//! Exact CIPC170 recentered stationarity budget; conditional only.
#![forbid(unsafe_code)]
const D: u128 = 1 << 40;
const LO: u128 = 152_301;
const HI: u128 = 152_302;
const M: u128 = 301;

fn radial(e: u128, rden: u128, lip: u128) -> bool {
    let Some(margin) = rden.checked_sub(M * lip) else { return false };
    margin * D > e * M * rden * rden
}

fn require(ok: bool) {
    assert!(ok);
}

fn main() {
    // Even with L=0, the old admissible radius is too small.
    require(!radial(LO, 1_000_000, 0));
    // Maximum r*m-L*r^2 is m^2/(4L), so L>=20 cannot close
    // this particular sufficient gate even at the lower residual endpoint.
    require(4 * 20 * M * M * LO >= D);
    require(4 * 19 * M * M * HI < D);
    require(radial(HI, 12_000, 19));
    require(!radial(HI, 12_000, 20));
    require(LO * M * 23_000 < D);
    require(LO * M * 24_000 > D);
    // At L=2700000, the old global maximum is smaller than LO.
    require(4 * 2_700_000 * M * M * LO > D);
    println!("CIPC173_BUDGET|field=CIPC170|chart_floor=1/301|old_radius=1/1000000|old_L=2700000|old_gate=FAIL|PASS");
    println!("CIPC173_TARGET|radius=1/12000|L_le=19|strict_radial=YES|conditional=YES|stationarity=OPEN|PASS");
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn exact_budget_and_controls() { main(); }
}
