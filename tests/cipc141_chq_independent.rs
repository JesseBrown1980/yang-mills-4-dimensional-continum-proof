// CIPC-141 independent CHQ1 integer residual checker, Rust 1.81.
// Row-oriented factorization and reverse-Horner checksum; no proof-seat imports.
#![forbid(unsafe_code)]
use std::io::Read;

const P: i128 = (1i128 << 61) - 1;
const LIMIT: i128 = 1i128 << 57;
fn root(d: i128) -> i128 {
    // d is positive and bounded by the input diagonal times S.
    let (mut lo, mut hi) = (0i128, LIMIT + 1);
    if d >= hi * hi { return hi; }
    while hi - lo > 1 {
        let m = (hi + lo) / 2;
        if m * m <= d { lo = m; } else { hi = m; }
    }
    lo
}
fn verify(a: &[i64], rr: &[i64], n: usize, sigma: i64, tau: i64, cb: u64)
    -> Result<(i128, i128), &'static str> {
    if n == 0 || n > 4096 || a.len() != n*n || rr.len() != n || cb > 40
        || sigma < 0 || tau < 0 { return Err("parameters"); }
    let lim = 1i128 << 62;
    if a.iter().any(|&x| (x as i128).abs() >= lim)
        || rr.iter().any(|&x| x < 0 || x as i128 >= lim) {
        return Err("range");
    }
    for i in 0..n {
        for j in 0..i {
            if a[i*n+j] != a[j*n+i] { return Err("symmetry"); }
        }
    }
    let s = 1i128 << cb;
    let mut l = vec![0i64; n*n];
    let mut off = vec![0i128; n];
    let mut diag = vec![0i128; n];
    for i in 0..n {
        for j in 0..i {
            let dot: i128 = (0..j).map(|k| l[i*n+k] as i128 * l[j*n+k] as i128).sum();
            let t = a[i*n+j] as i128 * s - dot;
            let pivot = l[j*n+j] as i128;
            let mut q = t / pivot;
            // Rust truncates toward zero; explicitly recover mathematical floor.
            if t < 0 && t % pivot != 0 { q -= 1; }
            if q.abs() > LIMIT { return Err("factor bound"); }
            let e = t - q*pivot;
            if e < 0 || e >= pivot { return Err("division remainder"); }
            l[i*n+j] = q as i64;
            off[i] += e;
            off[j] += e;
        }
        let ss: i128 = l[i*n..i*n+i].iter().map(|&x| x as i128 * x as i128).sum();
        let d = (a[i*n+i] as i128 - sigma as i128)*s - ss;
        if d <= 0 { return Err("pivot"); }
        let p = root(d);
        if p == 0 || p > LIMIT || p*p > d || (p+1)*(p+1) <= d {
            return Err("root");
        }
        l[i*n+i] = p as i64;
        diag[i] = ss+p*p;
    }
    let least = (0..n).map(|i| a[i*n+i] as i128*s-diag[i]-off[i]
        -s*(rr[i] as i128+tau as i128)).min().ok_or("empty")?;
    if least < 0 { return Err("residual"); }
    let ck = a.iter().chain(rr.iter()).rev().fold(0i128, |acc, &v|
        (3*acc + v as i128).rem_euclid(P));
    Ok((ck, least))
}
type ChqInput = (usize, i64, i64, u64, Vec<i64>, Vec<i64>);
fn read_input(buf: &[u8]) -> Result<ChqInput, &'static str> {
    if buf.len() < 36 || &buf[..4] != b"CHQ1" { return Err("header"); }
    let word = |p: usize| i64::from_le_bytes(buf[p..p+8].try_into().unwrap());
    let n = usize::try_from(word(4)).map_err(|_| "size")?;
    if n == 0 || n > 4096 || buf.len() != 36 + 8*(n*n+n) { return Err("size"); }
    let cb = u64::try_from(word(28)).map_err(|_| "scale")?;
    let a = (0..n*n).map(|i| word(36+8*i)).collect();
    let rr = (n*n..n*n+n).map(|i| word(36+8*i)).collect();
    Ok((n,word(12),word(20),cb,a,rr))
}
fn run() -> Result<(), &'static str> {
    let path = std::env::args_os().nth(1).ok_or("argument")?;
    let mut b = Vec::new();
    std::fs::File::open(path).map_err(|_| "open")?.read_to_end(&mut b).map_err(|_| "read")?;
    let (n,sigma,tau,cb,a,rr) = read_input(&b)?;
    if (n,sigma,tau,cb) != (2880,1i64<<31,1i64<<30,32) { return Err("D3P header"); }
    let (ck,least) = verify(&a,&rr,n,sigma,tau,cb)?;
    let bits = if least > 0 { 128-(least as u128).leading_zeros() as i64 } else { -1 };
    println!("CHOL|n={n}|sigma={sigma}|tau={tau}|chol_bits={cb}|checksum={ck}|certified=1|least_slack_bits={bits}");
    println!("CIPC141_RESIDUAL|least_slack={least}");
    Ok(())
}
fn main() {
    if let Err(e) = run() { eprintln!("CIPC141_FAIL|{e}"); std::process::exit(1); }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn integer_roots() {
        for d in 1..10000 { let p=root(d); assert!(p*p<=d && (p+1)*(p+1)>d); }
        assert_eq!(root(LIMIT*LIMIT), LIMIT);
    }
    #[test]
    fn positive_and_negative_controls() {
        let a=[1000,-30,-30,1000];
        assert!(verify(&a,&[0,0],2,32,8,16).is_ok());
        assert!(verify(&[1000,-31,-30,1000],&[0,0],2,32,8,16).is_err());
        assert!(verify(&[1,100,100,1],&[0,0],2,0,0,16).is_err());
        assert!(verify(&a,&[-1,0],2,32,8,16).is_err());
        assert!(verify(&a,&[10000,0],2,32,8,16).is_err());
        assert!(verify(&a,&[0,0],2,-1,8,16).is_err());
        assert!(read_input(b"CHQ1").is_err());
    }
}
