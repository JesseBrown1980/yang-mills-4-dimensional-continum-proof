//! CIPC165 independent integer crossing-support geometry census.
#![forbid(unsafe_code)]

type Site = [i32; 4];
type Step = (usize, i32);
const LINKS: usize = 5184;
const SIDE: i32 = 6;

fn link(x: Site, mu: usize) -> usize {
    let mut n = 0_usize;
    for t in x {
        n = n * 6 + usize::try_from(t.rem_euclid(SIDE)).expect("coordinate");
    }
    n * 4 + mu
}

fn sites(lo: i32, hi: i32) -> Vec<Site> {
    let mut out = Vec::new();
    for a in lo..hi {
        for b in lo..hi {
            for c in lo..hi {
                for d in lo..hi {
                    out.push([a, b, c, d]);
                }
            }
        }
    }
    out
}

fn perms(a: &mut [Step], k: usize, out: &mut Vec<Vec<Step>>) {
    if k == a.len() {
        out.push(a.to_vec());
    } else {
        for j in k..a.len() {
            a.swap(k, j);
            perms(a, k + 1, out);
            a.swap(k, j);
        }
    }
}

fn advance(x: &mut Site, st: Step) -> usize {
    let (mu, sg) = st;
    if sg == -1 {
        x[mu] -= 1;
    }
    let li = link(*x, mu);
    if sg == 1 {
        x[mu] += 1;
    }
    li
}

fn root(block: Site) -> Site {
    block.map(|v| 3 * v)
}

fn shifted(x: Site, y: Site) -> Site {
    std::array::from_fn(|i| x[i] + y[i])
}

fn wrap(x: Site) -> Site {
    x.map(|v| v.rem_euclid(SIDE))
}

fn census() -> (usize, usize, usize, usize) {
    let blocks = sites(0, 2);
    let offsets = sites(-1, 2);
    let mut owner = [None; LINKS];
    let mut tree = [false; LINKS];
    for (b, &block) in blocks.iter().enumerate() {
        let r = root(block);
        for mu in 0..4 {
            for &z in &offsets {
                if z[mu] == 1 {
                    let li = link(shifted(r, z), mu);
                    assert!(owner[li].replace(4 * b + mu).is_none());
                }
            }
        }
        for &z in &offsets {
            let mut x = r;
            for (mu, &sg) in z.iter().enumerate() {
                if sg != 0 {
                    let li = advance(&mut x, (mu, sg));
                    tree[li] = true;
                }
            }
        }
    }
    let crossings = owner.iter().filter(|v| v.is_some()).count();
    let tree_count = tree.iter().filter(|&&v| v).count();
    assert_eq!(crossings, 1728);
    assert_eq!(tree_count, 1280);
    assert!(tree.iter().zip(owner.iter()).all(|(&t, o)| !t || o.is_none()));
    let mut all_paths = 0_usize;
    let mut reverse_crossings = 0_usize;
    for (b, &block) in blocks.iter().enumerate() {
        let r = root(block);
        for mu in 0..4 {
            let f = 4 * b + mu;
            let mut endpoint = r;
            endpoint[mu] += 3;
            let mut count = 0_usize;
            for &z in &offsets {
                let mut st: Vec<_> = z.iter().enumerate().filter_map(|(i, &v)|
                    if v == 0 { None } else { Some((i, v)) }).collect();
                let mut ps = Vec::new();
                perms(&mut st, 0, &mut ps);
                for p in &ps {
                    for q in &ps {
                        let mut x = r;
                        let mut seen = 0_usize;
                        let steps = p.iter().copied().chain([(mu, 1); 3])
                            .chain(q.iter().rev().map(|&(i, sg)| (i, -sg)));
                        for st in steps {
                            let li = advance(&mut x, st);
                            if let Some(o) = owner[li] {
                                assert_eq!(o, f);
                                if st.1 == -1 {
                                    reverse_crossings += 1;
                                }
                                seen += 1;
                            }
                        }
                        assert_eq!(seen, 1);
                        assert_eq!(wrap(x), wrap(endpoint));
                        count += 1;
                    }
                }
            }
            assert_eq!(count, 10_473);
            all_paths += count;
        }
    }
    assert_eq!(reverse_crossings, 0);
    assert_eq!(all_paths, 670_272);
    (all_paths, crossings, tree_count, reverse_crossings)
}

fn main() {
    let (paths, crossings, trees, reverse) = census();
    println!("CIPC165_NATIVE|paths={paths}|crossings={crossings}|tree_links={trees}|reverse_crossings={reverse}|PASS");
}

#[cfg(test)]
mod tests {
    #[test]
    fn original_crossing_geometry() {
        assert_eq!(super::census(), (670_272, 1728, 1280, 0));
    }
}
