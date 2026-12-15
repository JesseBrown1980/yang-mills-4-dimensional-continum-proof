#![forbid(unsafe_code)]
type Mat = [[i128; 4]; 4];
fn mm(a: &Mat, b: &Mat) -> Mat {
    std::array::from_fn(|i| std::array::from_fn(|j| (0..4).map(|k| a[i][k]*b[k][j]).sum()))
}
fn norm(a: &Mat) -> i128 { a.iter().flatten().map(|x| x*x).sum() }
fn step(mut x: [usize;3], i: usize) -> [usize;3] { x[i]=(x[i]+1)%6; x }
fn link(x: [usize;3], i: usize, mask: usize) -> (i32,i32) {
    (i32::from(x[i]==5 && (mask & (1<<i))!=0), i32::from(x==[0,0,0] && i==0))
}
fn main() {
    let mut counts = [0;3];
    for z in 1i128..8 {
        for w in 0i128..8 {
            let b: Mat=std::array::from_fn(|i|std::array::from_fn(|j|z+if i==j {w} else {0}));
            let r=mm(&b,&b);
            for h in [[1i128,1,1,1],[1,2,3,4],[4,1,1,1]] {
                let s:i128=h.iter().map(|x|x*x).sum();
                let v:[i128;4]=std::array::from_fn(|i|(0..4).map(|j|r[i][j]*h[j]).sum());
                let a:i128=h.iter().zip(v.iter()).map(|(x,y)|x*y).sum();
                let f=s*s*norm(&r)-2*s*v.iter().map(|x|x*x).sum::<i128>()+a*a;
                let p:Mat=std::array::from_fn(|i|std::array::from_fn(|j|(if i==j {s} else {0})-h[i]*h[j]));
                let c=mm(&mm(&p,&r),&p);
                assert_eq!(norm(&c),s*s*f);
                assert!(f>=0);
                counts[0]+=1;
                counts[if 64*f<=49*a*a {1} else {2}]+=1;
            }
        }
    }
    assert_eq!(counts,[168,165,3]);
    println!("HS|checks=168|accept=165|reject=3|PASS|abstract_only=1");
    let beta=9i128.pow(12);
    let mut census=[0;5];
    for mask in 0..8 {
        for k in [0i128,16384,8192] {
            let mut hits=0;
            for x in 0..6 { for y in 0..6 { for z in 0..6 {
                let p=[x,y,z];
                for (i,j) in [(0,1),(0,2),(1,2)] {
                    let a=link(p,i,mask);
                    let b=link(step(p,i),j,mask);
                    let c=link(step(p,j),i,mask);
                    let d=link(p,j,mask);
                    assert_eq!((a.0+b.0-c.0-d.0).rem_euclid(2),0);
                    let e=a.1+b.1-c.1-d.1;
                    assert!(e.abs()<=1);
                    hits+=i128::from(e!=0);
                    census[3]+=1;
                }
            }}}
            assert_eq!(hits,4);
            let numerator=if k==0 {0} else {2*hits*beta};
            let regular=numerator<9720*(k*k+1);
            assert_eq!(regular,k!=8192);
            census[0]+=1;
            census[if regular {1} else {2}]+=1;
            for i in 0..3 {
                let mut p=[1,1,1];
                let mut sign=0;
                for _ in 0..6 {
                    let a=link(p,i,mask);
                    sign+=a.0;
                    assert_eq!(a.1,0);
                    p=step(p,i);
                }
                assert_eq!(sign.rem_euclid(2),i32::from((mask&(1<<i))!=0));
                census[4]+=1;
            }
        }
    }
    assert_eq!(census,[24,16,8,15552,72]);
    println!("REGULAR|fields=24|regular=16|excluded=8|plaquettes=15552|winding_checks=72|PASS");
}
