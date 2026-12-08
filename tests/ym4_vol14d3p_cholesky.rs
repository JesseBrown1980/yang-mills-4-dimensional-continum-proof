// VOL14-D3P certifier (tests/ym4_vol14d3p_cholesky.rs), called by ym4_vol14d3p_nonabelian_haug_floor.py for every piece.
// Fixed-point Cholesky certificate of one symmetric integer matrix (the D3K/D3O acceptance test), integer arithmetic only.
//
// Input (binary, little-endian): b"CHQ1", n: u64, sigma: i64, tau: i64, chol_bits: u64, then n*n i64 entries of AQ
// (row-major, must be exactly symmetric), then n i64 row radii rr.
// With S = 2^chol_bits, the factor is
//     d_j = (AQ_jj - sigma) S - sum_{k<j} L_jk^2 > 0,   L_jj = isqrt(d_j),
//     L_ij = floor((AQ_ij S - sum_{k<j} L_ik L_jk) / L_jj)        (i > j),
// and the matrix is accepted when every row i has
//     slack_i = AQ_ii S - (L L^T)_ii - sum_{j != i} |AQ_ij S - (L L^T)_ij| - S (rr_i + tau) >= 0.
// Then AQ - sigma I = L L^T / S + R / S with R diagonally dominant up to S (rr + tau), so every symmetric matrix within
// entrywise distance rr (row sums) of AQ is >= (sigma + tau) I - ... >= sigma I.  (Same floors and test as D3O's certify.)
// Overflow: every |L_ij| is checked <= 2^57, so each product is < 2^114 and every sum of at most 2^12 of them stays inside
// i128; n <= 4096 is checked.  Any failed check prints certified=0 and exits 1.
// Output: one line CHOL|n=|sigma=|tau=|chol_bits=|checksum=|certified=|least_slack_bits=
// checksum = sum over the input words w_t (as i128 residues) of w_t * 3^t mod (2^61 - 1), binding the run to its input.
use std::io::Read;

const MP: i128 = (1i128 << 61) - 1;
const LMAX: i64 = 1i64 << 57;

fn isqrt(v: u128) -> u128 {
    if v < 2 {
        return v;
    }
    // Newton from above: x_{k+1} = (x_k + v / x_k) / 2 decreases to floor(sqrt v).
    let mut x: u128 = 1u128 << ((128 - v.leading_zeros() + 1) / 2);
    loop {
        let y = (x + v / x) >> 1;
        if y >= x {
            break;
        }
        x = y;
    }
    while x * x > v {
        x -= 1;
    }
    while (x + 1) * (x + 1) <= v {
        x += 1;
    }
    x
}

fn fail(msg: &str, n: usize, sigma: i64, tau: i64, cb: u64, ck: i128) -> ! {
    println!("CHOL|n={}|sigma={}|tau={}|chol_bits={}|checksum={}|certified=0|least_slack_bits=-1|reason={}", n, sigma, tau, cb, ck, msg);
    std::process::exit(1);
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mut f = std::fs::File::open(&args[1]).expect("open");
    let mut buf = Vec::new();
    f.read_to_end(&mut buf).expect("read");
    if buf.len() < 36 || &buf[0..4] != b"CHQ1" {
        println!("CHOL|certified=0|reason=header");
        std::process::exit(1);
    }
    let rd = |o: usize| -> i64 {
        let mut b = [0u8; 8];
        b.copy_from_slice(&buf[o..o + 8]);
        i64::from_le_bytes(b)
    };
    let n = rd(4) as usize;
    let sigma = rd(12);
    let tau = rd(20);
    let cb = rd(28) as u64;
    if n == 0 || n > 4096 || cb > 40 || buf.len() != 36 + 8 * (n * n + n) {
        println!("CHOL|certified=0|reason=size");
        std::process::exit(1);
    }
    let mut a = vec![0i64; n * n];
    let mut rr = vec![0i64; n];
    let mut ck: i128 = 0;
    let mut pw: i128 = 1;
    for t in 0..(n * n + n) {
        let w = rd(36 + 8 * t);
        if t < n * n {
            a[t] = w;
        } else {
            rr[t - n * n] = w;
        }
        ck = (ck + (w as i128).rem_euclid(MP) * pw) % MP;
        pw = pw * 3 % MP;
    }
    for i in 0..n {
        for j in 0..i {
            if a[i * n + j] != a[j * n + i] {
                fail("asymmetric", n, sigma, tau, cb, ck);
            }
        }
        if rr[i] < 0 {
            fail("radius", n, sigma, tau, cb, ck);
        }
    }
    if tau < 0 || sigma < 0 {
        fail("parameters", n, sigma, tau, cb, ck);
    }
    let s: i128 = 1i128 << cb;
    let mut l = vec![0i64; n * n];
    let mut off = vec![0i128; n];
    let mut diag = vec![0i128; n]; // (L L^T)_ii
    for j in 0..n {
        let lj = &l[j * n..j * n + j].to_vec();
        let mut sq: i128 = 0;
        for k in 0..j {
            let v = lj[k] as i128;
            sq += v * v;
        }
        let d = ((a[j * n + j] - sigma) as i128) * s - sq;
        if d <= 0 {
            fail("pivot", n, sigma, tau, cb, ck);
        }
        let piv = isqrt(d as u128) as i128;
        if piv > LMAX as i128 {
            fail("bound", n, sigma, tau, cb, ck);
        }
        l[j * n + j] = piv as i64;
        diag[j] = sq + piv * piv;
        for i in (j + 1)..n {
            let li = &l[i * n..i * n + j];
            let mut acc: i128 = 0;
            for k in 0..j {
                acc += (li[k] as i128) * (lj[k] as i128);
            }
            let num = (a[i * n + j] as i128) * s - acc;
            let q = num.div_euclid(piv);
            if q > LMAX as i128 || q < -(LMAX as i128) {
                fail("bound", n, sigma, tau, cb, ck);
            }
            l[i * n + j] = q as i64;
            // residual entry R_ij = AQ_ij S - (L L^T)_ij with (L L^T)_ij = acc + L_ij L_jj
            let r = (num - q * piv).abs();
            off[i] += r;
            off[j] += r;
        }
    }
    let mut least: Option<i128> = None;
    let mut ok = true;
    for i in 0..n {
        let slack = (a[i * n + i] as i128) * s - diag[i] - off[i] - s * ((rr[i] as i128) + (tau as i128));
        if slack < 0 {
            ok = false;
        }
        least = Some(match least {
            None => slack,
            Some(m) => if slack < m { slack } else { m },
        });
    }
    let lv = least.unwrap();
    let bits: i64 = if lv > 0 { 128 - (lv as u128).leading_zeros() as i64 } else { -1 };
    println!("CHOL|n={}|sigma={}|tau={}|chol_bits={}|checksum={}|certified={}|least_slack_bits={}", n, sigma, tau, cb,
             ck, if ok { 1 } else { 0 }, bits);
    std::process::exit(if ok { 0 } else { 1 });
}
