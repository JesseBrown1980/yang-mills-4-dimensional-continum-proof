#![forbid(unsafe_code)]
type Mat = [[i128; 3]; 3];
type Vec3 = [i128; 3];
type Quat = [i128; 4];

fn dot<const N: usize>(a: &[i128; N], b: &[i128; N]) -> i128 {
    a.iter().zip(b).map(|(x, y)| x * y).sum()
}
fn mv(a: &Mat, v: &Vec3) -> Vec3 {
    a.map(|row| dot(&row, v))
}
fn mm(a: &Mat, b: &Mat) -> Mat {
    std::array::from_fn(|i| {
        std::array::from_fn(|j| (0..3).map(|k| a[i][k] * b[k][j]).sum())
    })
}
fn qm([a,x,y,z]: Quat, [b,i,j,k]: Quat) -> Quat {
    [a*b-x*i-y*j-z*k, a*i+x*b+y*k-z*j, a*j+y*b+z*i-x*k, a*k+z*b+x*j-y*i]
}
fn qc([a,x,y,z]: Quat) -> Quat { [a,-x,-y,-z] }

fn main() {
    let o = [1, 2, 2];
    let v = [0, 1, -1];
    let w = [4, -1, -1];
    let t: Mat = std::array::from_fn(|i| std::array::from_fn(|j| 8*o[i]*o[j]+18*v[i]*v[j]+w[i]*w[j]));
    let k: Mat = std::array::from_fn(|i| std::array::from_fn(|j| {
        assert_eq!(t[i][j]*o[j]%o[i],0);
        t[i][j]*o[j]/o[i]
    }));
    let pi = o.map(|x| x*x);
    assert_eq!(mv(&t,&o),o.map(|x|72*x));
    assert_eq!(mv(&t,&v),v.map(|x|36*x));
    assert_eq!(mv(&t,&w),w.map(|x|18*x));
    let (mut a,mut b,mut d)=(t,k,72i128);
    let (mut checks,mut periodic)=(0,0);
    for steps in 1..=6u32 {
        for (i,row) in b.iter().enumerate() {
            assert_eq!(row.iter().sum::<i128>(),d);
            for (j,&entry) in row.iter().enumerate() {
                assert_eq!(a[i][j]*o[j],entry*o[i]);
                assert_eq!(pi[i]*entry,pi[j]*b[j][i]);
            }
        }
        for x in -8..=8 {
            for y in -8..=8 {
                let f=[-4*(x+y),x,y];
                if f==[0;3] { continue; }
                assert_eq!(dot(&pi,&f),0);
                let g=mv(&b,&f);
                let vf=dot(&pi,&f.map(|z|z*z));
                let vg=dot(&pi,&g.map(|z|z*z));
                assert!(vg*4i128.pow(steps)<=vf*d*d);
                let mut loss=0;
                for (&p,row) in pi.iter().zip(&b) {
                    for (j,&bj) in row.iter().enumerate() {
                        for (l,&bl) in row.iter().enumerate() {
                            let delta=f[j]-f[l];
                            loss+=p*bj*bl*delta*delta;
                        }
                    }
                }
                assert_eq!(loss,2*(vf*d*d-vg));
                checks+=1;
            }
        }
        let diag: Vec3=std::array::from_fn(|i|(0..3).map(|j|a[i][j]*a[j][i]).sum());
        let tr=diag.iter().sum::<i128>();
        assert!(diag.iter().zip(pi).any(|(&x,p)|9*x!=p*tr));
        periodic+=1;
        let hidden=[0,1,-1];
        let hg=mv(&b,&hidden);
        assert_eq!(dot(&pi,&hg.map(|x|x*x))*4i128.pow(steps),dot(&pi,&hidden.map(|x|x*x))*d*d);
        a=mm(&a,&t);
        b=mm(&b,&k);
        d*=72;
    }
    assert_eq!(checks,1728);
    assert_eq!(periodic,6);
    println!("CIPC197-198|conditional_variance_checks={checks}|wrong_periodic_controls={periodic}|hidden_mode_controls=6|PASS|abstract_only=1");
    let bank=[[1,2,2,4],[2,1,4,2],[4,2,1,2],[3,4,0,0],[0,0,3,4],[2,-4,2,1]];
    let axes=[[0,1,0,0],[0,0,1,0],[0,0,0,1]];
    let mut force=0;
    for x in bank { for v in bank { for y in bank { for w in bank {
        let p=qm(qm(qm(x,v),qc(y)),qc(w));
        assert_eq!(dot(&p,&p),625*625);
        let grad=axes.map(|e|qm(e,p)[0]);
        assert_eq!(grad,[-p[1],-p[2],-p[3]]);
        let n=dot(&grad,&grad);
        assert_eq!(n,625*625-p[0]*p[0]);
        assert!(n<=2*625*(625-p[0]));
        force+=1;
    }}}}
    assert_eq!(force,1296);
    let mut rotations=0;
    for n in bank { for u in bank {
        let out=qm(n,u);
        assert_eq!(dot(&out,&out),625);
        assert_eq!(dot(&n,&out),25*u[0]);
        rotations+=1;
    }}
    println!("CIPC199|time_plaquette_force_controls={force}|quaternion_frame_controls={rotations}|PASS|rational_fields_only=1");
    let mut count=0;
    for n in 0..=128 { for d in 1..=64 {
        assert_eq!(256*n<=225*(n+d),31*n<=225*d);
        count+=1;
    }}
    assert_eq!(count,8256);
    // Rejection of a finite-bank-only certificate, even with perfect rare mass.
    let rare_den=1i128<<20;
    let rare=[1,rare_den-1];
    let f=[rare_den-1,-1];
    assert_eq!(dot(&rare,&f),0);
    let den=1024i128;
    let lam=den-1;
    assert!(16*lam>15*den);
    assert!(dot(&rare,&f.map(|x|(lam*x)*(lam*x)))*256>dot(&rare,&f.map(|x|x*x))*225*den*den);
    println!("CIPC200|threshold_equivalence_checks={count}|rare_hidden_mode_control=1|PASS|uniform_Wilson_estimates=OPEN");
}
