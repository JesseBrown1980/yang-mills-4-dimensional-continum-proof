#![forbid(unsafe_code)]
fn comparison() {
    let (mut checks, mut exact, mut false_without_residual) = (0u64, 0u64, 0u64);
    for u in 1..=8i128 {
        for v in 1..=8i128 {
            for l0 in 2..=12i128 {
                for l1 in 1..l0 {
                    let a = l0*u*u + l1*v*v;
                    let b = (l0-l1)*u*v;
                    let c = l0*v*v + l1*u*u;
                    let norm = u*u+v*v;
                    let det = a*c-b*b;
                    assert_eq!(det,l0*l1*norm*norm);
                    for x in 1..=8i128 {
                        for y in 1..=8i128 {
                            let s=a*x+b*y;
                            let t=b*x+c*y;
                            let qn=det*x*y;
                            let qd=s*t;
                            assert!(qn>=0 && qn<qd);
                            let (mn,md,mx,xd)=if s*y<=t*x {(s,x,t,y)} else {(t,y,s,x)};
                            assert!(mn<=md*l0*norm && mx>=xd*l0*norm);
                            assert!(l1*xd*mn*qd<=l0*mx*md*qn);
                            let hn=x*x+y*y;
                            let hr=x*s+y*t;
                            assert!(l1*xd*hr*qd<=l0*mx*hn*qn);
                            assert!(hr<=l0*norm*hn);
                            if x*v==y*u {
                                assert_eq!(l1*qd,l0*qn);
                                assert_eq!(mn*xd,mx*md);
                                exact+=1;
                            }
                            if l0*qn<l1*qd {false_without_residual+=1;}
                            checks+=1;
                        }
                    }
                }
            }
        }
    }
    assert_eq!(checks,270336);
    assert!(exact>0 && false_without_residual>0);
    println!("CIPC201|trial_comparison_checks={checks}|exact_vacuum={exact}|missing_residual_rejected={false_without_residual}|PASS");
}
fn neighbors(id:usize,l:usize)->[usize;6] {
    let x=id%l;
    let y=(id/l)%l;
    let z=id/(l*l);
    [(x+1)%l+l*y+l*l*z,(x+l-1)%l+l*y+l*l*z,x+l*((y+1)%l)+l*l*z,x+l*((y+l-1)%l)+l*l*z,x+l*y+l*l*((z+1)%l),x+l*y+l*l*((z+l-1)%l)]
}
fn geometry()->usize {
    let mut plaquettes_l4=0;
    for l in [4usize,5,6] {
        let n=l*l*l;
        let mut cycles=0usize;
        for a in 0..n {
            let na=neighbors(a,l);
            for (i,&b) in na.iter().enumerate() {
                assert_ne!(a,b);
                assert!(!na[..i].contains(&b));
                for c in neighbors(b,l) {
                    if c==a {continue;}
                    assert!(!na.contains(&c));
                    for d in neighbors(c,l) {
                        if d==b || d==a {continue;}
                        if neighbors(d,l).contains(&a) {cycles+=1;}
                    }
                }
            }
        }
        assert_eq!(cycles%8,0);
        let expected=3*n+if l==4 {3*l*l} else {0};
        assert_eq!(cycles/8,expected);
        if l==4 {plaquettes_l4=cycles/8-3*l*l;}
        println!("CIPC202|L={l}|links={}|girth=4|four_cycles={expected}|physical_Casimir_floor=12|PASS",3*n);
    }
    plaquettes_l4
}
fn main() {
    comparison();
    let ns=i128::try_from(geometry()).expect("spatial plaquette count");
    let beta_den=36i128;
    let exponent_n=2*ns;
    assert_eq!(ns,192);
    assert_eq!(3*exponent_n%(2*beta_den),0);
    let exponent=3*exponent_n/(2*beta_den);
    assert_eq!(exponent,16);
    assert_eq!((4*beta_den).pow(4),(1i128<<u32::try_from(exponent).expect("positive exponent"))*6561);
    assert!(11i128.pow(2)<8*4i128.pow(2));
    println!("CIPC203|beta=1/36|L=4|transfer_ratio_upper=1/6561|fixed_cutoff_only=1|PASS");
}
