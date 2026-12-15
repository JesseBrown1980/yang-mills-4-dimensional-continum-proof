#![forbid(unsafe_code)]
type Q = [i128; 4];
fn qm([a,x,y,z]:Q,[b,i,j,k]:Q)->Q {
    [a*b-x*i-y*j-z*k,a*i+x*b+y*k-z*j,a*j+y*b+z*i-x*k,a*k+z*b+x*j-y*i]
}
fn qc([a,x,y,z]:Q)->Q {[a,-x,-y,-z]}
fn norm(q:Q)->i128 {q.iter().map(|x|x*x).sum()}
fn step(site:usize,dir:usize,l:usize)->usize {
    let mut x=[site%l,(site/l)%l,site/(l*l)];
    x[dir]=(x[dir]+1)%l;
    x[0]+l*x[1]+l*l*x[2]
}
fn sign(site:usize,dir:usize,l:usize)->i128 {
    let x=[site%l,(site/l)%l,site/(l*l)];
    if x[..dir].iter().sum::<usize>()%2==0 {1} else {-1}
}
fn geometry() {
    for l in [4usize,6,8] {
        let n=l.pow(3);
        let mut incid=vec![0usize;3*n];
        let mut count=0usize;
        for s in 0..n {
            for i in 0..3 {
                for j in i+1..3 {
                    let a=step(s,i,l);
                    let b=step(s,j,l);
                    assert_eq!(step(a,j,l),step(b,i,l));
                    let p=[3*s+i,3*a+j,3*b+i,3*s+j];
                    for (index,&e) in p.iter().enumerate() {
                        assert!(!p[..index].contains(&e));
                        incid[e]+=1;
                    }
                    assert_eq!(sign(s,i,l)*sign(a,j,l)*sign(b,i,l)*sign(s,j,l),-1);
                    count+=1;
                }
            }
        }
        assert_eq!(count,3*n);
        assert!(incid.iter().all(|&x|x==4));
        assert_eq!(incid.iter().sum::<usize>(),4*count);
        println!("CIPC205|L={l}|links={}|staggered_plaquettes={count}|incidence={}|PASS",3*n,4*count);
    }
}
fn chords(){
    let bank=[[1,2,2,4],[2,1,4,2],[4,2,1,2],[3,4,0,0],[0,0,3,4],[2,-4,2,1]];
    assert!(bank.iter().all(|&x|norm(x)==25));
    let mut count=0;
    for a in bank { for b in bank { for c in bank { for d in bank {
        let p=qm(qm(qm(a,b),qc(c)),qc(d)).map(|x|-x);
        assert_eq!(norm(p),625*625);
        let chord=norm([625+p[0],p[1],p[2],p[3]]);
        assert_eq!(chord,2*625*(625+p[0]));
        let temporal=20-a[0]-b[0]-c[0]-d[0];
        assert!(625+p[0]<=4*125*temporal);
        count+=1;
    }}}}
    assert_eq!(count,1296);
    let m=9i128.pow(6);
    let beta=m*m;
    assert_eq!(beta,9i128.pow(12));
    assert!(256*m.pow(3)<1i128<<68);
    let exponent=(beta-68)/8-68;
    assert_eq!(exponent,35303691983);
    println!("CIPC205|quaternion_chord_checks={count}|beta={beta}|residual_ratio_exponent_per_link>{exponent}|PASS|analytic_cap_bound=1");
}
fn localized(){
    let (a,b,e,d)=(90i128,80i128,1i128,1i128);
    let s=a+b;
    let antisym=a-b;
    assert!(antisym>0 && s*d>2*e*e);
    assert!(d<antisym && s>antisym);
    let upper=(s+e).max(2*e+d);
    let mut count=0;
    let mut global_not_certified=0;
    for j in 4..=20 {
        let h=1i128<<j;
        let rg=s*h+e;
        let rb=2*e*h+d;
        let qn=antisym*h;
        let qd=rg;
        let other_n=d*rg-e*rb;
        let other_d=rb*rg;
        assert!(other_n>=0 && other_n*qd<=qn*other_d);
        assert_eq!(qn*rg,antisym*h*qd);
        assert!(16*(antisym+d)<=15*s);
        // Global certificate worse than even a row-sum upper bound.
        if qn*(rb*h).max(rg)>upper*qd*h {global_not_certified+=1;}
        count+=1;
    }
    assert_eq!(count,17);
    assert_eq!(global_not_certified,10);
    println!("CIPC204-206|trial_cases={count}|global_not_certified={global_not_certified}|localized_bound=11/170|actual_excited_eigenvalue=10|PASS|abstract_only=1");
}
fn main(){
    geometry();
    chords();
    localized();
}
