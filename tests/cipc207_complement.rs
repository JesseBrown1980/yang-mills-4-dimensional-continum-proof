#![forbid(unsafe_code)]
type V=[i128;4];
type M=[[i128;4];4];
fn dot(a:&V,b:&V)->i128 {a.iter().zip(b).map(|(x,y)|x*y).sum()}
fn mv(a:&M,b:&V)->V {a.map(|row|dot(&row,b))}
fn mm(a:&M,b:&M)->M {std::array::from_fn(|i|std::array::from_fn(|j|(0..4).map(|k|a[i][k]*b[k][j]).sum()))}
fn main(){
    let v=[[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]];
    let mut checks=0;
    let mut endpoint_controls=0;
    for a in 1..=6i128 {for b in 1..=6i128 {for c in 1..=6i128 {
        let lam=[24,a,b,c];
        let t:M=std::array::from_fn(|i|std::array::from_fn(|j|(0..4).map(|k|lam[k]*v[k][i]*v[k][j]).sum::<i128>()/4));
        // Use the unscaled integer matrix instead if division by four is not exact.
        let t=t.map(|row|row.map(|x|4*x));
        // Reconstruct directly to retain all residues; independent eigenvalue checks below.
        let t:M=std::array::from_fn(|i|std::array::from_fn(|j| {
            let exact:i128=(0..4).map(|k|lam[k]*v[k][i]*v[k][j]).sum();
            assert!(exact>=t[i][j]&&exact-t[i][j]<4);
            exact
        }));
        let l0=4*lam[0];
        for (k,w) in v.iter().enumerate(){assert_eq!(mv(&t,w),w.map(|x|4*lam[k]*x));}
        assert!(t.iter().flatten().all(|&x|x>0));
        let mut power=t;
        for n in 1..=5u32 {
            let m=l0.pow(n-1);
            // PSD domination by spectral coefficients in the exact eigenbasis.
            for (k,w) in v.iter().enumerate(){
                let e=4*lam[k];assert!(e.pow(n)<=m*e);
                assert_eq!(mv(&power,w),w.map(|x|e.pow(n)*x));
            }
            // A normalized compression to the last two states.
            let x=[0,0,1,-1];let y=[0,0,1,1];
            for z in [x,y,[0,0,1,0],[0,0,0,1]]{
                assert!(dot(&z,&mv(&power,&z))<=m*dot(&z,&mv(&t,&z)));
                checks+=1;
            }
            if n==2 {
                // Endpoint restriction includes intermediate visits to the discarded states.
                let killed_00=t[0][0]*t[0][0]+t[0][1]*t[1][0];
                assert!(power[0][0]>killed_00);
                endpoint_controls+=1;
            }
            power=mm(&power,&t);
        }
    }}}
    assert_eq!(checks,4320);
    assert_eq!(endpoint_controls,216);
    println!("CIPC207-208|compression_quadratic_checks={checks}|endpoint_restriction_controls={endpoint_controls}|PASS|abstract_only=1");
}
