#![forbid(unsafe_code)]
type Step = (usize, i32);
const DEN: u64 = 46_656;

fn permutations(steps: &[Step]) -> Vec<Vec<Step>> {
    if steps.is_empty() {
        return vec![Vec::new()];
    }
    let mut out = Vec::new();
    for (i, &s) in steps.iter().enumerate() {
        let mut rest = steps.to_vec();
        rest.remove(i);
        for p in permutations(&rest) {
            let mut row = vec![s];
            row.extend(p);
            out.push(row);
        }
    }
    out
}

fn link_type(x: [i32; 4], axis: usize) -> usize {
    let site = x.iter().fold(0_usize, |a, &v| {
        3 * a + usize::try_from((v + 1).rem_euclid(3)).expect("residue")
    });
    4 * site + axis
}

fn census() -> (u64, u64, usize, u64, u64) {
    let mut weighted = [0_u64; 324];
    let mut raw = [0_u64; 324];
    let mut paths = 0_u64;
    let mut total = 0_u64;
    let mut max_len = 0_usize;
    for mu in 0..4 {
        let mut dir_paths = 0_u64;
        let mut dir_weight = 0_u64;
        for i in 0..81 {
            let mut n = i;
            let mut offset = [0_i32; 4];
            for v in &mut offset {
                *v = n % 3 - 1;
                n /= 3;
            }
            let steps: Vec<Step> = offset
                .iter()
                .enumerate()
                .filter_map(|(axis, &v)| if v == 0 { None } else { Some((axis, v)) })
                .collect();
            let pp = permutations(&steps);
            let divisor = 81 * u64::try_from(pp.len() * pp.len()).expect("permutations");
            assert_eq!(DEN % divisor, 0);
            let w = DEN / divisor;
            for p in &pp {
                for q in &pp {
                    let mut seq = p.clone();
                    seq.extend([(mu, 1); 3]);
                    seq.extend(q.iter().rev().map(|&(axis, v)| (axis, -v)));
                    max_len = max_len.max(seq.len());
                    let len = u64::try_from(seq.len()).expect("length");
                    let mut x = [0_i32; 4];
                    for (axis, v) in seq {
                        if v < 0 {
                            x[axis] -= 1;
                        }
                        let k = link_type(x, axis);
                        weighted[k] += w * len;
                        raw[k] += w;
                        if v > 0 {
                            x[axis] += 1;
                        }
                    }
                    let mut end = [0_i32; 4];
                    end[mu] = 3;
                    assert_eq!(x, end);
                    dir_paths += 1;
                    dir_weight += w;
                }
            }
        }
        assert_eq!(dir_paths, 10_473);
        assert_eq!(dir_weight, DEN);
        paths += dir_paths;
        total += dir_weight;
    }
    assert!(weighted.iter().all(|&v| v > 0));
    let max_w = *weighted.iter().max().expect("nonempty");
    let max_raw = *raw.iter().max().expect("nonempty");
    (paths, total, max_len, max_w, max_raw)
}

fn budgets() -> (u128, u128, u128) {
    let kn = 2592_u128;
    let kd = 2303_u128;
    let qn = 685_u128;
    let qd = 81_u128;
    let beta = 485_000_u128;
    let tn = kd * kd * qd + 27 * kn * kn * qn;
    let td = kd * kd * qd;
    let an = 4 * qd * kd + 27 * qn * kn;
    let ad = 5 * qd * kd;
    let bn = 32 * tn * an;
    let bd = td * ad;
    assert!(bn < beta * bd);
    let bceil = bn.div_ceil(bd);
    assert_eq!(bceil, 484_785);
    let rhs = 5 * 388 * kn * kn * (115 * kn * kn + 2 * beta * kd * kd);
    let lhs = |n: u128| 2 * n * n * kd.pow(4);
    let n = 34_526_u128;
    assert!(lhs(n) >= rhs);
    assert!(lhs(n - 1) < rhs);
    let inverse = (388 * kn * kn * 5).div_ceil(2 * kd * kd);
    assert_eq!(inverse, 1229);
    (bceil, n, inverse)
}

fn main() {
    let (paths, weights, length, q, raw) = census();
    assert_eq!((paths, weights, length, q, raw), (41_892, 186_624, 11, 394_560, 47_808));
    assert_eq!(q * 81, DEN * 685);
    assert!(raw < q);
    let (bceil, n, inverse) = budgets();
    println!("CIPC155|paths={paths}|weight={weights}|types=324|max_length={length}|weighted_incidence={q}/{DEN}|raw_incidence={raw}/{DEN}|beta_ceiling={bceil}|beta_budget=485000|rho=2/5|N={n}|inverse={inverse}|CONDITIONAL_PASS");
}

#[test]
fn original_geometry() {
    assert_eq!(census(), (41_892, 186_624, 11, 394_560, 47_808));
}
#[test]
fn exact_budget() {
    assert_eq!(budgets(), (484_785, 34_526, 1229));
}
