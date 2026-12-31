/* Second program for the slice 2^3 as two layers 2x2: overlaps of the product of the 24 plaquette weights.  Integers only, unit 2^-54, products in 128 bits.
   Written from the formulas of the note of Review 132 without its programs.  What is different: the weight is not cut at a label; the states between the even and
   the odd faces of a layer are cut at the energy EC, and what is lost is measured from completeness; every allowance is added inside this program, so it prints upper
   bounds, and next to them the sums themselves for the comparison along other axes.  Proofs: note of Review 138, sections 2 to 4.
   usage: sums2 six.bin coef.txt out.txt EC */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int64_t L; typedef __int128 H; typedef uint64_t U;
#define SH 54
#define ONE ((L)1<<SH)
static void stop(const char*s){fprintf(stderr,"sums2: REJECTED: %s\n",s);exit(1);}
static inline L ab(L x){return x<0?-x:x;} static inline int im(int a,int b){return a<b?a:b;} static inline int iM(int a,int b){return a>b?a:b;}
static inline L fit(H x){if(x>((H)1<<62)||x<-((H)1<<62))stop("overflow");return(L)x;}
static inline L mu(L a,L b){return(L)(((H)a*b)>>SH);} static inline L mU(L a,L b){return fit(((H)a*b>>SH)+1);}            /* down / up, up for a,b>=0 */
static U rt(H x){U r=0;for(int b=63;b>=0;b--){U t=r|((U)1<<b);if((unsigned __int128)t*t<=(unsigned __int128)x)r=t;}return r;}
static L rU(L x){return x<=0?0:(L)rt((H)x<<SH)+1;}                                                                         /* root of a number in units, rounded up */
static inline int tri(int a,int b,int c){return !((a+b+c)&1)&&c<=a+b&&c>=abs(a-b);}
#define LM 15
static L*SJ;static inline int kk(int a,int b,int c,int d,int e,int f){return((((((a<<4|b)<<4)|c)<<4|d)<<4)|e)<<4|f;}
/* ---- unitary 9j: <((ab)c(de)f)k|((ad)g(be)h)k>; error of a value at most E9 units, tested for every value */
#define E9 ((L)96)
static L EM9;typedef struct{U k;L v;}Ce;static Ce*CA;static const U CM=((U)1<<22)-1;static long CN;
static L u9(int a,int b,int c,int d,int e,int f,int g,int h,int k){
  if(!tri(a,b,c)||!tri(d,e,f)||!tri(g,h,k)||!tri(a,d,g)||!tri(b,e,h)||!tri(c,f,k))return 0;
  U key=1;int z[9]={a,b,c,d,e,f,g,h,k};for(int i=0;i<9;i++){if(z[i]>LM)stop("label");key=key<<4|z[i];}
  U h0=key*0x9E3779B97F4A7C15ULL;h0^=h0>>31;h0&=CM;U x=h0;for(;;){U z=__atomic_load_n(&CA[x].k,__ATOMIC_ACQUIRE);if(!z)break;if(z==key)return CA[x].v;x=(x+1)&CM;}
  H s=0;int lo=iM(abs(a-k),iM(abs(d-h),abs(b-f))),hi=im(a+k,im(d+h,b+f));L m=0;if(hi>LM)stop("label of the 9j sum");
  for(int y=lo;y<=hi;y+=2){H t=((H)SJ[kk(a,d,g,h,k,y)]*SJ[kk(b,e,h,d,y,f)])>>62;t=(t*SJ[kk(c,f,k,y,a,b)])>>62;s+=(y&1?-1:1)*(y+1)*t;m+=y+1;}
  L q=(L)rt((H)((c+1)*(f+1)*(g+1)*(h+1))<<(2*SH));L v=fit((s*q)>>62);L er=fit(((H)5*m*q>>62)+4);if(er>E9)stop("error of a 9j");if(ab(v)>ONE+er)stop("9j above 1");
  #pragma omp critical(e9)
  {if(er>EM9)EM9=er;x=h0;while(CA[x].k&&CA[x].k!=key)x=(x+1)&CM;if(!CA[x].k){if(++CN*2>(long)CM)stop("cache");CA[x].v=v;__atomic_store_n(&CA[x].k,key,__ATOMIC_RELEASE);}}
  return v;}
/* ---- couplings ---- */
#define NC 30
typedef struct{L cf[3][NC],sq[5][NC];}Cp;static Cp CC[3];                    /* (n+1)[s^o w]_n and (n+1)[s^m w^2]_n at b, 2b, 4b (at the last two only o = m = 0) */
static L KA[3][NC],KD[NC],F4[2],TH[5][2],AL;static L*RHO;static int NR;static int SG[NC];
/* ---- geometry: site v = (v&1, v>>1); link v: v->v^1, link 4+v: v->v^2; legs R=v, U=4+v, L=v^1, D=4+(v^2) ---- */
typedef struct{int m;unsigned char t[2][24][2];L M[24][24];}Site;
static Site*site(int p,int R,int U_,int L_,int D){static Site*tab[3][12][12][12][12];if(iM(iM(R,U_),iM(L_,D))>11)stop("leg");Site**z=&tab[p][R][U_][L_][D];if(*z)return *z;
  Site*s=calloc(1,sizeof(Site));int a=0,b=0;
  for(int j=abs(R-U_);j<=R+U_;j+=2)for(int q=abs(L_-D);q<=L_+D;q+=2)if(tri(j,q,p)&&tri(R,U_,j)&&tri(L_,D,q)){if(a>23)stop("site");s->t[0][a][0]=j;s->t[0][a++][1]=q;}
  for(int j=abs(U_-L_);j<=U_+L_;j+=2)for(int q=abs(D-R);q<=D+R;q+=2)if(tri(j,q,p)&&tri(U_,L_,j)&&tri(D,R,q)){if(b>23)stop("site");s->t[1][b][0]=j;s->t[1][b++][1]=q;}
  if(a!=b)stop("two trees");s->m=a;
  for(int i=0;i<a;i++)for(int k=0;k<a;k++){int j=s->t[0][i][0],q=s->t[0][i][1],J=s->t[1][k][0],Q=s->t[1][k][1];int e=(L_+D-q)/2+(D+R-Q)/2+(J+Q-p)/2;L x=u9(R,U_,j,D,L_,q,Q,J,p);s->M[i][k]=e&1?-x:x;}
  for(int i=0;i<a;i++)for(int k=0;k<=i;k++){H t=0;for(int l=0;l<a;l++)t+=(H)s->M[i][l]*s->M[k][l];t=(t>>SH)-(i==k?ONE:0);if((t<0?-t:t)>(H)a*(2*E9+2)+2)stop("recoupling not orthogonal");}
  return *z=s;}
typedef struct{unsigned char k[8];int e,off,dim;Site*s[4];}Set;
typedef struct{int c[4];int n,cap;int(*k)[4];int*e;L*W[3][3];L*Q[3][5],*R[3][5];int nl;}Face;      /* label tuples (h[x],u[x^1],h[x^2],u[x]) with the corner spins c, by energy; W[coupling][o]: n x nl */
typedef struct{Face*f[2];int nr;int*rs;}Grp;                                             /* members: rows of the first face, prefixes of the second */
typedef struct{int P[4],EM,EC,ns,na,N,NM;Set*S;int*set;int*mem[2];int*grp[2];int*i0[2],*i1[2];Grp*G[2];int ng[2];}Pat; /* basis 0 (tree of the even faces), 1 (odd faces) */
static Face*FT[17][17][17][17];static int FEC,FEM;
static int cmpf(const void*a,const void*b){const int*x=a,*y=b;for(int i=0;i<5;i++)if(x[i]!=y[i])return x[i]<y[i]?-1:1;return 0;}
static Face*face(int a,int b,int c,int d){Face**z=&FT[a][b][c][d];if(*z)return *z;Face*f=calloc(1,sizeof(Face));f->c[0]=a;f->c[1]=b;f->c[2]=c;f->c[3]=d;int cap=64,n=0;int(*t)[5]=malloc(20*cap);
  for(int A=0;A<=FEC;A++)for(int D=0;A+D<=FEC;D++)if(tri(A,D,a))for(int B=0;A+B+D<=FEC;B++)if(tri(B,A,b))for(int C=0;A+B+C+D<=FEC;C++)if(tri(D,C,c)&&tri(C,B,d)){if(n==cap)t=realloc(t,20*(cap*=2));t[n][0]=A+B+C+D;t[n][1]=A;t[n][2]=B;t[n][3]=C;t[n++][4]=D;}
  qsort(t,n,20,cmpf);f->n=n;f->k=malloc(16*(n+1));f->e=malloc(4*(n+1));for(int i=0;i<n;i++){f->e[i]=t[i][0];memcpy(f->k[i],t[i]+1,16);}free(t);while(f->nl<n&&f->e[f->nl]<=FEM)f->nl++;return *z=f;}
/* ---- one plaquette: matrix elements of sum_n cf[n] chi_n on the tuples of one face ---- */
static L EW[3],WM[3],RS[3]; /* per coupling, over all faces used: error bound of an element, largest element, largest column sum of |elements| */
static L chi(const Face*f,int i,int j,int n){ /* <j| state with label n round the face |i>, without the factor (n+1)^2 (prod (k+1)/prod (k'+1))^(1/2) */
  const int*k=f->k[i],*l=f->k[j],*c=f->c;L x=u9(k[0],k[3],c[0],n,n,0,l[0],l[3],c[0]);if(!x)return 0;x=mu(x,u9(k[1],k[0],c[1],n,n,0,l[1],l[0],c[1]));x=mu(x,u9(k[3],k[2],c[2],n,n,0,l[3],l[2],c[2]));return mu(x,u9(k[2],k[1],c[3],n,n,0,l[2],l[1],c[3]));}
static L ratio(const Face*f,int i,int j){const int*k=f->k[i],*l=f->k[j];H a=(k[0]+1)*(k[1]+1)*(k[2]+1)*(k[3]+1),b=(l[0]+1)*(l[1]+1)*(l[2]+1)*(l[3]+1);return(L)rt((a<<(2*SH))/b);}
static void elem(const Face*f,int i,int j,const L*const*cf,int m,L*out,L*err){H s[8]={0},e[8]={0};const int*k=f->k[i],*l=f->k[j];int lo=0,hi=99;for(int h=0;h<4;h++){lo=iM(lo,abs(k[h]-l[h]));hi=im(hi,k[h]+l[h]);if((k[h]-l[h]-k[0]+l[0])&1){for(int o=0;o<m;o++)out[o]=0;return;}}
  L r=ratio(f,i,j);for(int n=lo;n<=hi;n+=2){if(n>LM)stop("character");L x=chi(f,i,j,n);H y=((H)x*r>>SH)*(n+1)*(n+1);if(SG[n]<0)y=-y;H ey=((H)r*(4*E9+8)>>SH)*(n+1)*(n+1)+2*(n+1)*(n+1);for(int o=0;o<m;o++){s[o]+=y*cf[o][n];e[o]+=ey*cf[o][n]+((H)(n+1)<<SH)+ONE;}}
  for(int o=0;o<m;o++){out[o]=fit(s[o]>>SH);err[o]=fit((e[o]>>SH)+2);}}
static void weights(Face*f,int c,int top){if(f->Q[c][2*top])return;const L*cf[3]={CC[c].cf[0],CC[c].cf[1],CC[c].cf[2]},*sq[5];for(int m=0;m<5;m++)sq[m]=CC[c].sq[m];L ew=0,wm=0,rs=0;
  for(int o=0;o<=top;o++)f->W[c][o]=malloc(8*((size_t)f->n*f->nl+1));for(int m=0;m<=2*top;m++){f->Q[c][m]=malloc(8*(f->nl+1));f->R[c][m]=malloc(8*(f->nl+1));}
  for(int i=0;i<f->nl;i++){H sum[3]={0};for(int j=0;j<f->n;j++){L v[3],e[3];for(int o=0;o<3;o++)v[o]=e[o]=0;elem(f,i,j,cf,top+1,v,e);for(int o=0;o<=top;o++){f->W[c][o][(size_t)j*f->nl+i]=v[o];if(e[o]>ew)ew=e[o];if(ab(v[o])>wm)wm=ab(v[o]);sum[o]+=ab(v[o]);}}
    for(int o=0;o<=top;o++)if(fit(sum[o])>rs)rs=(L)sum[o];
    L v[5],e[5];elem(f,i,i,sq,2*top+1,v,e);for(int m=0;m<=2*top;m++){f->Q[c][m][i]=v[m];f->R[c][m][i]=e[m];}}
  for(int i=0;i<f->nl;i++)for(int j=0;j<i;j++)for(int o=0;o<=top;o++)if(ab(f->W[c][o][(size_t)j*f->nl+i]-f->W[c][o][(size_t)i*f->nl+j])>2*ew+4)stop("face not symmetric");
  if(ew>EW[c])EW[c]=ew;if(wm>WM[c])WM[c]=wm;if(rs>RS[c])RS[c]=rs;}
/* ---- states ---- */
static int cmps(const void*a,const void*b){const Set*x=a,*y=b;if(x->e!=y->e)return x->e<y->e?-1:1;return memcmp(x->k,y->k,8);}
static Site*at(const int*P,const unsigned char*k,int v){return site(P[v],k[v],k[4+v],k[v^1],k[4+(v^2)]);}
static void walk(Pat*p,unsigned char*k,int i,int left,int*cap){if(i==8){int d=1;Set s;for(int v=0;v<4;v++){s.s[v]=at(p->P,k,v);d*=s.s[v]->m;if(!d)return;}memcpy(s.k,k,8);s.e=p->EC-left;s.dim=d;if(p->ns==*cap)p->S=realloc(p->S,sizeof(Set)*(*cap*=2));p->S[p->ns++]=s;return;}
  for(int m=0;m<=im(left,11);m++){k[i]=m;walk(p,k,i+1,left-m,cap);}k[i]=0;}
static const int XF[2][2]={{0,3},{1,2}};
static inline int tree(int basis,int v){return(v==0||v==3)?basis:1-basis;}  /* which list a site uses: 0 = (RU)(LD), 1 = (UL)(DR) */
typedef struct{U key;int a;}Ord;static int cmpo(const void*a,const void*b){const Ord*x=a,*y=b;return x->key<y->key?-1:x->key>y->key?1:x->a<y->a?-1:x->a>y->a;}
static void corners(const Set*s,int basis,const int*ix,int x,int*c){const Site*const*t=(const Site*const*)s->s;c[0]=t[x]->t[0][ix[x]][0];c[1]=t[x^1]->t[1][ix[x^1]][0];c[2]=t[x^2]->t[1][ix[x^2]][1];c[3]=t[x^3]->t[0][ix[x^3]][1];(void)basis;}
static int where(const Face*f,const unsigned char*k,int x){int t[5]={0,k[x],k[4+(x^1)],k[x^2],k[4+x]};t[0]=t[1]+t[2]+t[3]+t[4];int lo=0,hi=f->n;while(lo<hi){int m=(lo+hi)/2,z[5]={f->e[m],f->k[m][0],f->k[m][1],f->k[m][2],f->k[m][3]};int c=cmpf(z,t);if(!c)return m;if(c<0)lo=m+1;else hi=m;}stop("tuple");return -1;}
static void unrank(const Set*s,int r,int*ix){for(int v=0;v<4;v++){ix[v]=r%s->s[v]->m;r/=s->s[v]->m;}}
static Pat*pattern(const int*P,int EM,int EC){Pat*p=calloc(1,sizeof(Pat));memcpy(p->P,P,16);p->EM=EM;p->EC=EC;int cap=1024;p->S=malloc(sizeof(Set)*cap);unsigned char k[8]={0};walk(p,k,0,EC,&cap);qsort(p->S,p->ns,sizeof(Set),cmps);
  for(int i=0;i<p->ns;i++){p->S[i].off=p->N;p->N+=p->S[i].dim;if(p->S[i].e<=EM){p->NM=p->N;p->na=i+1;}}
  p->set=malloc(4*p->N);for(int i=0;i<p->ns;i++)for(int r=0;r<p->S[i].dim;r++)p->set[p->S[i].off+r]=i;
  for(int b=0;b<2;b++){Ord*o=malloc(sizeof(Ord)*p->N);p->grp[b]=malloc(4*p->N);p->i0[b]=malloc(4*p->N);p->i1[b]=malloc(4*p->N);p->mem[b]=malloc(4*p->N);
    for(int i=0;i<p->ns;i++)for(int r=0;r<p->S[i].dim;r++){int ix[4];unrank(&p->S[i],r,ix);U key=0;for(int v=0;v<4;v++){const unsigned char*t=p->S[i].s[v]->t[tree(b,v)][ix[v]];key=key<<8|t[0]<<4|t[1];}o[p->S[i].off+r].key=key;o[p->S[i].off+r].a=p->S[i].off+r;}
    qsort(o,p->N,sizeof(Ord),cmpo);int ng=0;for(int i=0;i<p->N;i++)if(!i||o[i].key!=o[i-1].key)ng++;p->ng[b]=ng;p->G[b]=calloc(ng,sizeof(Grp));int g=-1;
    for(int i=0,at0=0;i<p->N;){int j=i;while(j<p->N&&o[j].key==o[i].key)j++;Grp*z=&p->G[b][++g];const Set*s=&p->S[p->set[o[i].a]];int ix[4],c[4];unrank(s,o[i].a-s->off,ix);
      for(int h=0;h<2;h++){int x=XF[b][h];corners(s,b,ix,x,c);z->f[h]=face(c[0],c[1],c[2],c[3]);}
      int nr=0,emin=z->f[1]->e[0];while(nr<z->f[0]->n&&z->f[0]->e[nr]+emin<=EC)nr++;z->nr=nr;z->rs=malloc(4*(nr+1));int t=at0;for(int r=0;r<nr;r++){z->rs[r]=t;for(int q=0;q<z->f[1]->n&&z->f[0]->e[r]+z->f[1]->e[q]<=EC;q++)t++;}z->rs[nr]=t;if(t-at0!=j-i)stop("a group is not a full product");
      for(int m=i;m<j;m++){int a=o[m].a;const Set*y=&p->S[p->set[a]];int r=where(z->f[0],y->k,XF[b][0]),q=where(z->f[1],y->k,XF[b][1]);p->grp[b][a]=g;p->i0[b][a]=r;p->i1[b][a]=q;p->mem[b][z->rs[r]+q]=a;}
      at0=t;i=j;}
    free(o);}
  return p;}
/* ---- table: V[d][a] for d of energy <= EM, a of energy <= EA, both in basis 0; parity of the labels round face 0 separated; orders 0..top ---- */
typedef struct{int N,A,top;L vm[3];L*v;L*tE[3],*tO[3];L rho;}Tab;                     /* v[(d*A+a)*2*(top+1) + 2 o + parity]; t: roots of the lost norms per state */
static const int BIN[3][3]={{1,0,0},{1,1,0},{1,2,1}};
static Tab table(Pat*p,int EA,int c,int top){Tab T;memset(&T,0,sizeof T);int A=0;while(A<p->NM&&p->S[p->set[A]].e<=EA)A++;T.N=p->NM;T.A=A;T.top=top;int O=top+1;T.v=calloc((size_t)T.N*A*2*O,8);if(!T.v)stop("memory");
  for(int b=0;b<2;b++)for(int g=0;g<p->ng[b];g++)for(int h=0;h<2;h++)weights(p->G[b][g].f[h],c,top);
  if(EW[c]>>40)stop("error of the faces");const L ef=2*mU(WM[c],EW[c])+4,eo=4*ef; /* error of a product of two faces; the same for the orders 1 and 2, whose binomial factors add up to 4 at most */
  L*lost[2];H ym=0,yl=0;for(int b=0;b<2;b++)lost[b]=calloc((size_t)(b?A:p->NM)*3,8);
  #pragma omp parallel
  {L*y[3];for(int o=0;o<O;o++)y[o]=calloc(p->N,8);int*tg=malloc(4*p->ng[0]);char*on=calloc(p->ng[0],1);H*out=malloc(16*1000000),*hz=malloc(16*4000000);L m0=0,m1=0;
   for(int b=0;b<2;b++){
   #pragma omp for schedule(dynamic,8)
   for(int a=0;a<(b?A:p->NM);a++){ /* b=1: column a in basis 1; b=0: only the norms of the rows */
    Grp*g=&p->G[b][p->grp[b][a]];Face*f0=g->f[0],*f1=g->f[1];int i0=p->i0[b][a],i1=p->i1[b][a],nt=0;H nn[3]={0},lo[3]={0};H l1=0;
    for(int r=0;r<g->nr;r++){L w0[3];int any=0;for(int o=0;o<O;o++){w0[o]=f0->W[c][o][(size_t)r*f0->nl+i0];any|=w0[o]!=0;}if(!any)continue;int m=g->rs[r+1]-g->rs[r];
      for(int q=0;q<m;q++){L w1[3];any=0;for(int o=0;o<O;o++){w1[o]=f1->W[c][o][(size_t)q*f1->nl+i1];any|=w1[o]!=0;}if(!any)continue;L x[3];for(int o=0;o<O;o++){H t=0;for(int k=0;k<=o;k++)t+=(H)BIN[o][k]*w0[k]*w1[o-k];x[o]=fit(t>>SH);nn[o]+=(H)x[o]*x[o];lo[o]+=ab(x[o]);}
        if(!b)continue;int s=p->mem[1][g->rs[r]+q];const Set*S=&p->S[p->set[s]];int ix[4];unrank(S,s-S->off,ix);int d[4];const L*M[4];int st[4];for(int v=0;v<4;v++){d[v]=S->s[v]->m;M[v]=&S->s[v]->M[0][0];st[v]=tree(1,v);}
        /* amplitude in basis 0 */
        for(int e3=0;e3<d[3];e3++)for(int e2=0;e2<d[2];e2++){L z=mu(st[3]?M[3][e3*24+ix[3]]:M[3][ix[3]*24+e3],st[2]?M[2][e2*24+ix[2]]:M[2][ix[2]*24+e2]);if(!z)continue;for(int e1=0;e1<d[1];e1++)for(int e0=0;e0<d[0];e0++){L z2=mu(st[1]?M[1][e1*24+ix[1]]:M[1][ix[1]*24+e1],st[0]?M[0][e0*24+ix[0]]:M[0][ix[0]*24+e0]);L zf=mu(z,z2);if(!zf)continue;
            int s2=S->off+e0+d[0]*(e1+d[1]*(e2+d[2]*e3));int gg=p->grp[0][s2];if(!on[gg]){on[gg]=1;tg[nt++]=gg;}int me=p->G[0][gg].rs[p->i0[0][s2]]+p->i1[0][s2];for(int o=0;o<O;o++){y[o][me]=mu(x[o],zf);if(ab(y[o][me])>m0)m0=ab(y[o][me]);}{L z3=0;for(int o=0;o<O;o++)if(ab(y[o][me])>z3)z3=ab(y[o][me]);l1+=z3;}}}}}
    /* lost norm: <a|(product of the two faces, order o)^2|a> - |part kept|^2, both with their errors */
    for(int o=0;o<O;o++){static const int B4[5]={1,4,6,4,1};H xo=0;for(int m=0;m<=2*o;m++){L q0=f0->Q[c][m][i0],q1=f1->Q[c][2*o-m][i1],r0=f0->R[c][m][i0],r1=f1->R[c][2*o-m][i1];xo+=(o==2?B4[m]:o==1?(m==1?2:1):1)*((H)q0*q1+(H)ab(q0)*r1+(H)ab(q1)*r0+(H)r0*r1);}
      L q=fit((xo>>SH)+8)-fit(nn[o]>>SH)+2*mU(fit(lo[o]),eo)+8;if(q<0)stop("lost norm negative");lost[b][3*(size_t)a+o]=q;}
    if(!b)continue;if(l1>m1)m1=fit(l1);
    for(int t=0;t<nt;t++){Grp*G=&p->G[0][tg[t]];Face*h0=G->f[0],*h1=G->f[1];int n0=0,n1=0;while(n0<h0->nl&&n0<G->nr&&h0->e[n0]+h1->e[0]<=p->EM)n0++;while(n1<h1->nl&&h0->e[0]+h1->e[n1]<=p->EM)n1++;int nc=G->rs[1]-G->rs[0];
      /* order o of the product: k0 on the first face, k1 on the second, k in y, multinomial factor o!/(k0! k1! k!) */
      if(n0&&n1){if((size_t)n0*nc>4000000||(size_t)n0*n1>1000000)stop("scratch");
        for(int o=0;o<O;o++)for(int par=0;par<2;par++){memset(out,0,16*(size_t)n0*n1);int some=0;
          for(int k1=0;k1<=o;k1++){memset(hz,0,16*(size_t)n0*nc);int any=0;
            for(int k0=0;k0<=o-k1;k0++){int k=o-k1-k0,mul=o==2&&(k0==1||k1==1||k==1)?2:1;
              for(int r=0;r<G->nr;r++){if((h0->k[r][0]&1)!=par)continue;int m=G->rs[r+1]-G->rs[r];const L*w=h0->W[c][k0]+(size_t)r*h0->nl,*yy=y[k]+G->rs[r];
                for(int i=0;i<n0;i++){H wi=(H)w[i]*mul;if(!wi)continue;H*z=hz+(size_t)i*nc;for(int q=0;q<m;q++)if(yy[q]){z[q]+=wi*yy[q];any=1;}}}}
            if(!any)continue;some=1;for(int i=0;i<n0;i++){H*z=hz+(size_t)i*nc,*u=out+(size_t)i*n1;for(int q=0;q<nc;q++){L zq=fit(z[q]>>SH);if(!zq)continue;const L*w1=h1->W[c][k1]+(size_t)q*h1->nl;for(int j=0;j<n1;j++)u[j]+=(H)zq*w1[j];}}}
          if(!some)continue;for(int i=0;i<n0;i++){int r1=G->rs[i+1]-G->rs[i];for(int j=0;j<n1&&j<r1;j++){if(h0->e[i]+h1->e[j]>p->EM)break;int d=p->mem[0][G->rs[i]+j],pr=(par^h0->k[i][0])&1;T.v[((size_t)d*A+a)*2*O+2*o+pr]=fit(out[(size_t)i*n1+j]>>SH);}}}}
      for(int o=0;o<O;o++)memset(y[o]+G->rs[0],0,8*(size_t)(G->rs[G->nr]-G->rs[0]));on[tg[t]]=0;}}}
   #pragma omp critical(mm)
   {if(m0>ym)ym=m0;if(m1>yl)yl=m1;}
   for(int o=0;o<O;o++)free(y[o]);free(tg);free(on);free(out);free(hz);}
  /* columns to basis 0 */
  #pragma omp parallel for schedule(static)
  for(int d=0;d<T.N;d++)for(int i=0;i<p->na;i++){const Set*S=&p->S[i];if(S->off>=A)break;L*v=T.v+((size_t)d*A+S->off)*2*O;H t[600];if(S->dim*2*O>600||S->dim>64)stop("set");memset(t,0,sizeof t);
     for(int r=0;r<S->dim;r++){int ix[4];unrank(S,r,ix);for(int r2=0;r2<S->dim;r2++){int jx[4];unrank(S,r2,jx);L z=ONE;for(int s=0;s<4;s++)z=mu(z,tree(1,s)?S->s[s]->M[jx[s]][ix[s]]:S->s[s]->M[ix[s]][jx[s]]);if(z)for(int h=0;h<2*O;h++)t[r2*2*O+h]+=(H)z*v[r*2*O+h];}}
     for(int h=0;h<S->dim*2*O;h++)v[h]=fit(t[h]>>SH);}
  for(int b=0;b<2;b++){int n=b?A:p->NM;for(int o=0;o<3;o++){L*q=calloc(n,8);(b?T.tO:T.tE)[o]=q;if(o>top)continue;for(int i=0;i<p->na&&p->S[i].off<n;i++){L m=0;for(int r=0;r<p->S[i].dim;r++)if(lost[b][3*(size_t)(p->S[i].off+r)+o]>m)m=lost[b][3*(size_t)(p->S[i].off+r)+o];for(int r=0;r<p->S[i].dim;r++)q[p->S[i].off+r]=rU(m);}}free(lost[b]);}
  for(size_t i=0;i<(size_t)T.N*A;i++)for(int o=0;o<O;o++){L z=ab(T.v[i*2*O+2*o])+ab(T.v[i*2*O+2*o+1]);if(z>T.vm[o])T.vm[o]=z;}
  /* rounding: y after the recoupling is wrong by eo + 4 max|face|^2 (4 E9 + 8); an entry is a sum of at most 9 terms (orders), each wrong by (column sums)^2 err(y) + |y|_1 err(two faces) + floors;
     the last recoupling has at most 64 components: a unit vector, so a factor 8 for the errors; the entries it acts on are a row of the table restricted to one label set, of norm at most (int V^2 |d|^2)^(1/2) with at most 24 components in use, so their sum stays below 8 (v+1) */
  {H w2=mU(WM[c],WM[c]),ey=eo+4*((w2*(4*E9+8))>>SH)+4,q=(((H)mU(RS[c],RS[c])*ey)>>SH)+((yl*ef)>>SH)+4*(H)(RS[c]>>SH)+64;L vm=0;for(int o=0;o<O;o++)if(T.vm[o]>vm)vm=T.vm[o];T.rho=fit(8*9*q+(((H)8*(vm+ONE)*(4*E9+8))>>SH)+64);}
  printf("table %d%d%d%d coupling %d: rows %d columns %d intermediate %d; largest %lld/1024, rounding %lld, lost norm vacuum %lld, worst %lld\n",p->P[0],p->P[1],p->P[2],p->P[3],c,T.N,A,p->N,(long long)(ym>>44),(long long)T.rho,(long long)T.tO[0][0],(long long)T.tO[0][A-1]);fflush(stdout);
  return T;}
/* ---- product of a state a of the pattern p with a closed state b, both in basis 0: components in p ---- */
typedef struct{int d;L v,e;}Fu;
static int setof(const Pat*p,const unsigned char*k,int e){int lo=0,hi=p->ns;Set q;memcpy(q.k,k,8);q.e=e;while(lo<hi){int m=(lo+hi)/2,c=cmps(&p->S[m],&q);if(!c)return m;if(c<0)lo=m+1;else hi=m;}return -1;}
static void legs(const unsigned char*k,int v,int*z){int R=k[v],U_=k[4+v],L_=k[v^1],D=k[4+(v^2)];if(!tree(0,v)){z[0]=R;z[1]=U_;z[2]=L_;z[3]=D;}else{z[0]=U_;z[1]=L_;z[2]=D;z[3]=R;}}
static int fuse(const Pat*p,int a,const Pat*c,int b,Fu*out,int cap){const Set*s=&p->S[p->set[a]],*t=&c->S[c->set[b]];int ia[4],ib[4],n=0;unrank(s,a-s->off,ia);unrank(t,b-t->off,ib);unsigned char d[8];int e=0;for(int l=0;l<8;l++){d[l]=abs(s->k[l]-t->k[l]);e+=d[l];}
  for(;;){int id=setof(p,d,e);if(e<=p->EM&&id>=0){const Set*u=&p->S[id];H f=1,g=1;for(int l=0;l<8;l++){f*=(s->k[l]+1)*(t->k[l]+1);g*=d[l]+1;}if(f>>18)stop("link factor");L lf=(L)rt((f<<(2*SH))/g),sf[4][24];
      for(int v=0;v<4;v++){int x[4],y[4],z[4];legs(s->k,v,x);legs(t->k,v,y);legs(d,v,z);const unsigned char*m=s->s[v]->t[tree(0,v)][ia[v]],*r=t->s[v]->t[tree(0,v)][ib[v]];for(int i=0;i<u->s[v]->m;i++){const unsigned char*w=u->s[v]->t[tree(0,v)][i];
          sf[v][i]=mu(mu(u9(x[0],x[1],m[0],y[0],y[1],r[0],z[0],z[1],w[0]),u9(x[2],x[3],m[1],y[2],y[3],r[1],z[2],z[3],w[1])),u9(m[0],m[1],p->P[v],r[0],r[1],0,w[0],w[1],p->P[v]));}}
      for(int r=0;r<u->dim;r++){int ix[4];unrank(u,r,ix);L z=mu(mu(sf[0][ix[0]],sf[1][ix[1]]),mu(sf[2][ix[2]],sf[3][ix[3]]));if(n==cap)stop("components");out[n].d=u->off+r;out[n].v=fit((H)z*lf>>SH);out[n++].e=fit(((H)lf*(12*E9+16)>>SH)+2);}}
    else if(e>p->EM)stop("component above the table");
    int l=0;while(l<8){if(d[l]+2<=s->k[l]+t->k[l]){d[l]+=2;e+=2;break;}e-=d[l];d[l]=abs(s->k[l]-t->k[l]);e+=d[l];l++;}if(l==8)break;}
  return n;}
/* ---- weights of the vertical plaquettes: K, one and two insertions ---- */
static void kay(const Set*s,const L*A0,const L*A1,const L*A2,L*k){L k0=ONE,k1=0,k2=0;for(int l=0;l<8;l++){int m=s->k[l];if(A2)k2=mu(k2,A0[m])+2*mu(k1,A1[m])+mu(k0,A2[m]);if(A1)k1=mu(k1,A0[m])+mu(k0,A1[m]);k0=mu(k0,A0[m]);}k[0]=k0;k[1]=k1;k[2]=k2;}
static int flux(const Set*s){return((s->k[0]+s->k[2])&1)|((s->k[4]+s->k[5])&1)<<1;}
static FILE*O;static void pr(H x){char b[48];int n=0;if(x<0){fputc('-',O);x=-x;}do{b[n++]='0'+(int)(x%10);x/=10;}while(x);while(n)fputc(b[--n],O);} static void ps(H x){fputc(' ',O);pr(x);}
static inline int sgn(int z,int f){return((z&f)&1)^(((z&f)>>1)&1);}
typedef struct{int a,b;}Pr;typedef struct{int n,off[5];Pr*p;L*m0,*m1;L sm0,sm1;int*fs;Fu*f;L t0,t1,t0k;L rf,ef;}Prs; /* pairs (I,I'), by the flux of I'; weights K K' and with one insertion; product rows */
static Prs pairs(Pat*p,Pat*c,int e,const Tab*T){Prs q;memset(&q,0,sizeof q);for(int w=0;w<2;w++){q.n=0;for(int f=0;f<4;f++){q.off[f]=q.n;for(int b=0;b<c->NM;b++){const Set*t=&c->S[c->set[b]];if(flux(t)!=f)continue;for(int a=0;a<p->NM&&p->S[p->set[a]].e+t->e<=e;a++){if(w){q.p[q.n].a=a;q.p[q.n].b=b;}q.n++;}}}q.off[4]=q.n;if(!w)q.p=malloc(8*q.n);}
  q.m0=malloc(8*q.n);q.m1=malloc(8*q.n);q.fs=malloc(4*(q.n+1));int cap=1<<20,n=0;q.f=malloc(sizeof(Fu)*cap);H s0=0,s1=0,t0=0,t1=0,t0k=0;
  for(int i=0;i<q.n;i++){L x[3],y[3];kay(&p->S[p->set[q.p[i].a]],KA[0],KA[1],0,x);kay(&c->S[c->set[q.p[i].b]],KA[0],KA[1],0,y);q.m0[i]=mu(x[0],y[0]);q.m1[i]=mu(x[1],y[0])+mu(x[0],y[1]);s0+=q.m0[i]+20;s1+=q.m1[i]+200;
    if(cap-n<4000)q.f=realloc(q.f,sizeof(Fu)*(cap*=2));q.fs[i]=n;n+=fuse(p,q.p[i].a,c,q.p[i].b,q.f+n,4000);H r=0,g=0,u0=0,u1=0;for(int j=q.fs[i];j<n;j++){L v=ab(q.f[j].v)+q.f[j].e;r+=v;g+=q.f[j].e;u0+=(H)v*T->tE[0][q.f[j].d];if(T->top)u1+=(H)v*T->tE[1][q.f[j].d];}
    if(fit(r)>q.rf)q.rf=(L)r;if(fit(g)>q.ef)q.ef=(L)g;L a=fit((u0>>SH)+1),b=fit((u1>>SH)+1);t0+=(H)(q.m0[i]+20)*mU(a,a);t1+=(H)(q.m0[i]+20)*mU(b,b);t0k+=(H)(q.m1[i]+200)*mU(a,a);}
  q.fs[q.n]=n;q.sm0=fit(s0);q.sm1=fit(s1);q.t0=rU(fit((t0>>SH)+1));q.t1=rU(fit((t1>>SH)+1));q.t0k=rU(fit((t0k>>SH)+1));return q;}
/* norms of a function a: N0 = |x|, N1 = |x with insertion|, N0k = |x| with the inserted weight; E.. = bounds of the errors in the same norms; sn = root of the integral of V^2 |a|^2 */
typedef struct{L N0,N1,N0k,E0,E1,E0k,sn;}Nm;
static L nrm(const L*x,const L*m,int n,int ex){H s=0;for(int i=0;i<n;i++)s+=(H)(m[i]+ex)*(L)(((H)x[i]*x[i]>>SH)+1);return rU(fit((s>>SH)+1));}
static L err0(const Nm*a,const Nm*b,L th,L fl){return mU(a->N0,b->E0)+mU(a->E0,b->N0)+mU(a->E0,b->E0)+mU(mU(a->sn,b->sn),th)+fl;}
static L err1(const Nm*a,const Nm*b,L th0,L th1,L fl){return mU(a->N0k,b->E0k)+mU(a->E0k,b->N0k)+mU(a->E0k,b->E0k)+mU(a->N1,b->E0)+mU(a->E1,b->N0)+mU(a->E1,b->E0)+mU(b->N1,a->E0)+mU(b->E1,a->N0)+mU(b->E1,a->E0)+mU(mU(a->sn,b->sn),fit((H)th1+8*(H)th0))+fl;}
static L top3(L w,L d,L k){L z=ab(w)+d;return mU(k+16,mU(z,z));}
static const char*NAME[4]={"c","px","pd","p2"};
int main(int ac,char**av){if(ac!=5)stop("arguments: six.bin coef.txt out.txt EC");FILE*f=fopen(av[1],"rb");L n;if(!f||fread(&n,8,1,f)!=1)stop("file");L*k=malloc(8*n),*v=malloc(8*n);if(fread(k,8,n,f)!=(size_t)n||fread(v,8,n,f)!=(size_t)n)stop("file");fclose(f);SJ=calloc(1<<24,8);
  for(L i=0;i<n;i++){int z[6];for(int j=0;j<6;j++)z[j]=(int)(k[i]>>(4*(5-j)))&15;static const int pm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};for(int p=0;p<6;p++)for(int s=0;s<4;s++){int t[6];for(int j=0;j<3;j++){int up=s&&(s-1)!=j;t[j]=z[pm[p][j]+(up?3:0)];t[j+3]=z[pm[p][j]+(up?0:3)];}L*w=&SJ[kk(t[0],t[1],t[2],t[3],t[4],t[5])];if(*w&&*w!=v[i])stop("6j table contradicts itself");*w=v[i];}} /* the file lists many symbols more than once */
  CA=calloc(CM+1,sizeof(Ce));f=fopen(av[2],"r");long long x;if(!f)stop("coef");
#define RD(z) {if(fscanf(f,"%lld",&x)!=1)stop("coef");z=x;}
  for(int o=0;o<3;o++)for(int i=0;i<NC;i++)RD(CC[0].cf[o][i])
  for(int o=0;o<5;o++)for(int i=0;i<NC;i++)RD(CC[0].sq[o][i])
  for(int c=1;c<3;c++){for(int i=0;i<NC;i++)RD(CC[c].cf[0][i]) for(int i=0;i<NC;i++)RD(CC[c].sq[0][i])}
  for(int o=0;o<3;o++)for(int i=0;i<NC;i++)RD(KA[o][i])
  for(int i=0;i<NC;i++)RD(KD[i])
  RD(F4[0]) RD(F4[1]) RD(AL) for(int q=0;q<4;q++)for(int o=0;o<2;o++)RD(TH[q][o]) RD(NR) RHO=malloc(8*NR);for(int i=0;i<NR;i++)RD(RHO[i])
  fclose(f);O=fopen(av[3],"w");int EC=atoi(av[4]);FEC=EC+1;FEM=11;
  {Face*g=face(0,0,0,0);SG[0]=SG[1]=1;for(int i=1;i+1<g->n;i++){if(g->k[i][0]!=i)stop("loop");L z=mu(chi(g,i,i+1,1),ratio(g,i,i+1))*4;if(ab(ab(z)-ONE)>200*E9)stop("character");SG[i+1]=z>0?SG[i]:-SG[i];}for(int i=g->n;i<NC;i++)SG[i]=SG[i-2]*SG[0];}
  static const int PP[4][4]={{0,0,0,0},{1,1,0,0},{1,0,0,1},{2,0,0,0}},em[4]={10,9,10,10},ea[4]={10,7,6,6},mult[4]={1,4,4,8},dp[4]={1,4,4,3},ep[4]={0,2,2,2};
  Pat*c=pattern(PP[0],10,EC);Tab Tc=table(c,10,0,2);
  /* ---- closed table: symmetry (two different sums), first element ---- */
  for(int a=0;a<Tc.N;a++)for(int b=0;b<a;b++)for(int o=0;o<3;o++)for(int g=-1;g<2;g+=2){const L*y=Tc.v+((size_t)a*Tc.A+b)*6+2*o,*z=Tc.v+((size_t)b*Tc.A+a)*6+2*o;L d=ab(y[0]+g*y[1]-z[0]-g*z[1]);H l=0;for(int h=0;h<=o;h++)l+=(H)BIN[o][h]*((H)Tc.tE[h][a]*Tc.tO[o-h][b]+(H)Tc.tE[h][b]*Tc.tO[o-h][a]);if(d>fit(l>>SH)+2*Tc.rho+4)stop("closed table not symmetric");}
  for(int g=-1;g<2;g+=2){H s[3]={0};for(int i=0;i<NC;i++){L a=KA[0][i],b=KA[1][i],d=KA[2][i],a2=mu(a,a),z[3]={mu(a2,a2),4*mu(mu(a2,a),b),4*mu(mu(a2,a),d)+12*mu(a2,mu(b,b))};for(int o=0;o<3;o++)s[o]+=g<0&&(i&1)?-z[o]:z[o];}
    for(int o=0;o<3;o++){H l=0;for(int h=0;h<=o;h++)l+=(H)BIN[o][h]*Tc.tE[h][0]*Tc.tO[o-h][0];if(ab(fit(s[o])-Tc.v[2*o]-g*Tc.v[2*o+1])>fit(l>>SH)+Tc.rho+8000)stop("first element");}} /* sum a_n^4 and its first two derivatives */
  /* ---- sums for the slice: Z and two insertions, eight twists: xy, and bits (xz, yz) ---- */
  L*K=malloc(24*Tc.N);for(int a=0;a<Tc.N;a++)kay(&c->S[c->set[a]],KA[0],KA[1],KA[2],K+3*a);
  for(int tw=0;tw<2;tw++)for(int z=0;z<4;z++){H s[3]={0},e[3]={0};for(int a=0;a<Tc.N;a++)for(int b=0;b<Tc.A;b++){const L*y=Tc.v+((size_t)a*Tc.A+b)*6;L w[3],d[3];for(int o=0;o<3;o++){w[o]=y[2*o]+(tw?-1:1)*y[2*o+1];H l=0;for(int h=0;h<=o;h++)l+=(H)BIN[o][h]*Tc.tE[h][a]*Tc.tO[o-h][b];d[o]=fit(l>>SH)+Tc.rho+2;}
      const L*g=K+3*a,*h=K+3*b;L k0=mu(g[0],h[0]),k1=mu(g[1],h[0])+mu(g[0],h[1]),k2=mu(g[2],h[0])+2*mu(g[1],h[1])+mu(g[0],h[2]);L q0=mu(w[0],w[0]),q1=2*mu(w[0],w[1]),q2=2*mu(w[0],w[2])+2*mu(w[1],w[1]);
      L a0=ab(w[0]),a1=ab(w[1]),a2=ab(w[2]);L r0=2*mU(a0,d[0])+mU(d[0],d[0]),r1=2*(mU(a0,d[1])+mU(a1,d[0])+mU(d[0],d[1])),r2=2*(mU(a0,d[2])+mU(a2,d[0])+mU(d[0],d[2]))+4*mU(a1,d[1])+2*mU(d[1],d[1]);
      H t0=(H)k0*q0>>SH,t1=((H)k0*q1+(H)k1*q0)>>SH,t2=((H)k0*q2+2*(H)k1*q1+(H)k2*q0)>>SH;int m=sgn(z,flux(&c->S[c->set[b]]));s[0]+=m?-t0:t0;s[1]+=m?-t1:t1;s[2]+=m?-t2:t2;
      e[0]+=(((H)(k0+20)*r0)>>SH)+20*((a0*(H)a0>>(2*SH))+1)+8;e[1]+=(((H)(k0+20)*r1+(H)(k1+200)*r0)>>SH)+500*(((H)a0*(a0+a1)>>(2*SH))+1)+8;e[2]+=(((H)(k0+20)*r2+2*(H)(k1+200)*r1+(H)(k2+6000)*r0)>>SH)+8000*(((H)(a0+a1+a2)*(a0+a1+a2)>>(2*SH))+1)+8;}
    fprintf(O,"Z %d %d",tw,z);for(int o=0;o<3;o++){ps(s[o]);ps(e[o]);}fputc('\n',O);}
  Tab T2=table(c,10,1,0),T4=table(c,10,2,0);
  L*nc=malloc(8*Tc.N);H zt=0,zt2=0,w2=0;for(int a=0;a<Tc.N;a++){L y=ab(T2.v[((size_t)a*T2.A+a)*2])+ab(T2.v[((size_t)a*T2.A+a)*2+1])+mU(T2.tE[0][a],T2.tO[0][a])+T2.rho; /* parts with even and odd characters: |even| + |odd| covers the layer with and without the twist */ nc[a]=mU(y,F4[0]);zt+=mU(K[3*a]+4,nc[a]);y=ab(T4.v[((size_t)a*T4.A+a)*2])+ab(T4.v[((size_t)a*T4.A+a)*2+1])+mU(T4.tE[0][a],T4.tO[0][a])+T4.rho;L g[3];kay(&c->S[c->set[a]],KD,0,0,g);zt2+=mU(g[0]+4,mU(y,F4[1]));if(!a){fprintf(O,"N %lld %lld\n",(long long)nc[0],(long long)mU(y,F4[1]));}}
  for(int a=0;a<Tc.N;a++){L g[3],h[3];kay(&c->S[c->set[a]],KD,0,0,g);for(int b=0;b<T2.A;b++){kay(&c->S[c->set[b]],KD,0,0,h);const L*y=T2.v+((size_t)a*T2.A+b)*2;L z=ab(y[0]+y[1])+fit((H)T2.tE[0][a]*T2.tO[0][b]>>SH)+T2.rho+2;w2+=(H)(mu(g[0],h[0])+20)*(mU(z,z))>>SH;w2+=1;}}
  fprintf(O,"T");ps(zt);ps(zt2);ps(w2);fputc('\n',O);free(T2.v);free(T4.v);
  int ns=0;while(ns<c->NM&&c->S[c->set[ns]].e<=6)ns++;{int m=0;while(m<c->ns&&c->S[m].e<=6)m++;if(m!=NR)stop("number of label sets of the layer");}
  /* ---- the four kinds of vertical links ---- */
  for(int q=0;q<4;q++){Pat*p=q?pattern(PP[q],em[q],EC+(em[q]&1)):c;Tab T=q?table(p,ea[q],0,1):Tc;Prs P=pairs(p,c,em[q],&T);int N=T.A,W=2*(T.top+1);L*sn=malloc(8*N);
    if(q){Tab D=table(p,ea[q],1,0);for(int a=0;a<N;a++){L y=ab(D.v[((size_t)a*D.A+a)*2])+ab(D.v[((size_t)a*D.A+a)*2+1])+mU(D.tE[0][a],D.tO[0][a])+D.rho;sn[a]=rU(mU(y,F4[0]));}free(D.v);}else for(int a=0;a<N;a++)sn[a]=rU(nc[a]);
    L kp=q==0?ONE:q==3?KA[0][2]:mu(KA[0][1],KA[0][1]);int np=P.n;L*X[2][2];for(int i=0;i<4;i++){X[i>>1][i&1]=malloc(8*(size_t)np*N);if(!X[i>>1][i&1])stop("memory");}
    #pragma omp parallel for schedule(static)
    for(int a=0;a<N;a++)for(int i=0;i<np;i++){H s[4]={0};for(int j=P.fs[i];j<P.fs[i+1];j++){const L*y=T.v+((size_t)P.f[j].d*N+a)*W;H g=P.f[j].v;s[0]+=g*(y[0]+y[1]);s[1]+=g*(y[0]-y[1]);s[2]+=g*(y[2]+y[3]);s[3]+=g*(y[2]-y[3]);}for(int h=0;h<4;h++)X[h&1][h>>1][(size_t)a*np+i]=fit(s[h]>>SH);}
    Nm*M[2];L s0=rU(P.sm0),s1=rU(P.sm1);for(int tw=0;tw<2;tw++){M[tw]=malloc(sizeof(Nm)*N);
      #pragma omp parallel for schedule(static)
      for(int a=0;a<N;a++){Nm*m=&M[tw][a];const L*x0=X[tw][0]+(size_t)a*np,*x1=X[tw][1]+(size_t)a*np;m->N0=nrm(x0,P.m0,np,20);m->N1=nrm(x1,P.m0,np,20);m->N0k=nrm(x0,P.m1,np,200);L r0=mU(P.rf,T.rho)+mU(P.ef,T.vm[0])+4,r1=mU(P.rf,T.rho)+mU(P.ef,T.vm[1])+4;
        m->E0=mU(T.tO[0][a],P.t0)+mU(s0,r0);m->E1=mU(T.tO[0][a],P.t1)+mU(T.tO[1][a],P.t0)+mU(s0,r1);m->E0k=mU(T.tO[0][a],P.t0k)+mU(s1,r0);m->sn=sn[a];}}
    L xm=0,xm1=0;for(int h=0;h<4;h++)for(size_t i=0;i<(size_t)np*N;i++){L z=ab(X[h&1][h>>1][i]);if(h<2){if(z>xm)xm=z;}else if(z>xm1)xm1=z;}
    H u=(xm>>SH)+1,u1=(xm1>>SH)+1;L fl0=fit((H)np*(20*u*u+2*u+2)),fl1=fit((H)np*(200*u*u+45*u*u1+8*(u+u1)+8));
    int*ex=malloc(4*N),*fx=malloc(4*N),*en=malloc(4*N);L*Ka=malloc(8*N);for(int a=0;a<N;a++){const Set*s=&p->S[p->set[a]];ex[a]=s->k[0]+s->k[1]+s->k[2]+s->k[3];en[a]=s->e;fx[a]=flux(s);L g[3];kay(s,KA[0],0,0,g);Ka[a]=g[0];}
    printf("kind %s pairs %d products %d row sum %lld/1024 largest %lld %lld /1024 lost norms %lld %lld floors %lld %lld\n",NAME[q],np,P.fs[np],(long long)(P.rf>>44),(long long)(xm>>44),(long long)(xm1>>44),(long long)P.t0,(long long)P.t1,(long long)fl0,(long long)fl1);fflush(stdout);
    /* ---- first column: classes (energy in direction x, y, vertical), upper bounds of sum K_t W_0t^2 and of sum K_t (W_0t + 2 AL W_0t[S])^2 ---- */
    static H col[6][6][2][4][4];static long cn[6][6];memset(col,0,sizeof col);memset(cn,0,sizeof cn);L dm=0;
    #pragma omp parallel
    {L*wa=malloc(8*np),*wb=malloc(8*np);static H lc[6][6][2][4][4];
     #pragma omp threadprivate(lc)
     memset(lc,0,sizeof lc);long ln[6][6]={{0}};L ld=0;
     #pragma omp for schedule(dynamic,4)
     for(int a=0;a<N;a++)for(int tw=0;tw<2;tw++){const L*x0=X[tw][0]+(size_t)a*np,*x1=X[tw][1]+(size_t)a*np;int rdy=0;
       for(int b=0;b<=a;b++){int e=en[a]+en[b]+ep[q];if(e>10||e<2||fx[a]!=fx[b])continue;if(!rdy){for(int i=0;i<np;i++){wa[i]=mu(P.m0[i],x0[i]);wb[i]=mu(P.m1[i],x0[i])+mu(P.m0[i],x1[i]);}rdy=1;}
         const L*y0=X[tw][0]+(size_t)b*np,*y1=X[tw][1]+(size_t)b*np;L g0[4],g1[4];for(int g=0;g<4;g++){H r=0,s=0;for(int i=P.off[g];i<P.off[g+1];i++){r+=(H)wa[i]*y0[i];s+=(H)wb[i]*y0[i]+(H)wa[i]*y1[i];}g0[g]=fit(r>>SH);g1[g]=fit(s>>SH);}
         L d0=err0(&M[tw][a],&M[tw][b],TH[q][0],fl0),d1=err1(&M[tw][a],&M[tw][b],TH[q][0],TH[q][1],fl1);if(d0>ld)ld=d0;L kt=mu(mu(Ka[a],Ka[b]),kp);int cx=(ex[a]+ex[b])/2,cy=(e-ep[q])/2-cx,m=a==b?1:2;if(!tw)ln[cx][cy]+=m;
         for(int z=0;z<4;z++){H r=0,s=0;for(int g=0;g<4;g++){if(sgn(z,g)){r-=g0[g];s-=g1[g];}else{r+=g0[g];s+=g1[g];}}L w=fit(r+(2*(H)AL*s>>SH));lc[cx][cy][tw][z][0]+=m*top3(fit(r),d0,kt);lc[cx][cy][tw][z][2]+=m*mu(kt,mu(fit(r),fit(r)));lc[cx][cy][tw][z][3]+=m*mu(kt,mu(w,w));lc[cx][cy][tw][z][1]+=m*top3(w,d0+2*mU(AL,d1)+2,kt);}}}
     #pragma omp critical(co)
     {if(ld>dm)dm=ld;for(int i=0;i<6;i++)for(int j=0;j<6;j++){cn[i][j]+=ln[i][j];for(int t=0;t<2;t++)for(int z=0;z<4;z++)for(int o=0;o<4;o++)col[i][j][t][z][o]+=lc[i][j][t][z][o];}}
     free(wa);free(wb);}
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(cn[i][j]){fprintf(O,"C %s %d %d %d %ld",NAME[q],2*i,2*j,ep[q],cn[i][j]*mult[q]);for(int t=0;t<2;t++)for(int z=0;z<4;z++)for(int o=0;o<4;o++)ps(col[i][j][t][z][o]*mult[q]*dp[q]);fputc('\n',O);}
    /* ---- blocks: s = (s0,s1) closed, energy 2, 4 or 6, t = (a,b) of this kind ---- */
    static const int etop[4]={0,8,6,4};static H bl[4][4][6][6][4][2][4][2];static long bn[4][4][6][6][4];static L LN[2][2][4][5];memset(bl,0,sizeof bl);memset(bn,0,sizeof bn);L db=0;
    typedef struct{int n;int*a;L*y[2];Nm*m[2];}Yy;Yy*Y=calloc(ns,sizeof(Yy));Fu*fu=malloc(sizeof(Fu)*4000);
    for(int i=0;i<ns;i++){const Set*si=&c->S[c->set[i]];if(si->e==6&&!q)continue;int tp=(si->e?etop[si->e/2]:8)-ep[q]-en[0];Yy*z=&Y[i];z->a=malloc(4*N);for(int a=0;a<N&&en[a]<=tp;a++)z->a[z->n++]=a;if(!z->n){free(z->a);continue;}
      L rr=(L)(rt((H)RHO[c->set[i]]<<20)+1); /* root of rho, unit 2^-20 */
      for(int tw=0;tw<2;tw++){z->y[tw]=malloc(8*(size_t)np*z->n);z->m[tw]=malloc(sizeof(Nm)*z->n);if(!z->y[tw])stop("memory");}
      #pragma omp parallel for schedule(dynamic,4)
      for(int g=0;g<z->n;g++){Fu fv[4000];int m=fuse(p,z->a[g],c,i,fv,4000);for(int tw=0;tw<2;tw++){L*y=z->y[tw]+(size_t)g*np;H*ac=calloc(np,16);H er=0;for(int j=0;j<m;j++){if(fv[j].d>=N)stop("column");const L*x0=X[tw][0]+(size_t)fv[j].d*np;H w=fv[j].v;for(int h=0;h<np;h++)ac[h]+=w*x0[h];er+=(H)(ab(fv[j].v)+fv[j].e)*M[tw][fv[j].d].E0+(H)fv[j].e*M[tw][fv[j].d].N0;}
          for(int h=0;h<np;h++)y[h]=fit(ac[h]>>SH);free(ac);Nm*o=&z->m[tw][g];memset(o,0,sizeof(Nm));o->N0=nrm(y,P.m0,np,20);o->E0=fit((er>>SH)+2)+mU(s0,2);o->sn=fit(((H)sn[z->a[g]]*rr>>20)+1);}}
      L ym=0;for(int tw=0;tw<2;tw++)for(size_t h=0;h<(size_t)np*z->n;h++){L w=ab(z->y[tw][h]);if(w>ym)ym=w;}H yu=(ym>>SH)+1;
      for(int j=0;j<=i;j++){const Set*sj=&c->S[c->set[j]];int Es=si->e+sj->e;if(sj->e>2||Es<2||Es>6||(Es==6&&!q)||!Y[j].n)continue;Yy*zj=&Y[j];int fs=flux(si)^flux(sj),sx=(si->k[0]+si->k[1]+si->k[2]+si->k[3]+sj->k[0]+sj->k[1]+sj->k[2]+sj->k[3])/2,sy=Es/2-sx,mm=i==j?1:2;L gi[3],gj[3];kay(si,KA[0],0,0,gi);kay(sj,KA[0],0,0,gj);L ks=mu(gi[0],gj[0]);
        L fl=fit((H)np*(20*(yu+64)*(yu+64)+4*(yu+64)));
        #pragma omp parallel
        {L*wa=malloc(8*np);
        #pragma omp for schedule(dynamic,2)
        for(int g=0;g<z->n;g++){int a=z->a[g];for(int tw=0;tw<2;tw++){const L*ya=z->y[tw]+(size_t)g*np;int rdy=0;for(int h=0;h<zj->n;h++){int b=zj->a[h],Et=en[a]+en[b]+ep[q];if(Et>etop[Es/2]||Et<2||(fx[a]^fx[b])!=fs)continue;if(!rdy){for(int r=0;r<np;r++)wa[r]=mu(P.m0[r],ya[r]);rdy=1;}
            const L*yb=zj->y[tw]+(size_t)h*np;L w[4];for(int r=0;r<4;r++){H s=0;for(int l=P.off[r];l<P.off[r+1];l++)s+=(H)wa[l]*yb[l];w[r]=fit(s>>SH);}
            L d=err0(&z->m[tw][g],&zj->m[tw][h],TH[q][0],fl),kt=mu(ks,mu(mu(Ka[a],Ka[b]),kp));int tx=(ex[a]+ex[b])/2,ty=(Et-ep[q])/2-tx;H val[4],low[4];L raw[4];for(int zz=0;zz<4;zz++){H r=0;for(int l=0;l<4;l++)r+=sgn(zz,l)?-(H)w[l]:(H)w[l];raw[zz]=fit(r);val[zz]=(H)mm*top3(raw[zz],d,kt);low[zz]=(H)mm*mu(kt,mu(raw[zz],raw[zz]));}
            #pragma omp critical(bb)
            {if(d>db)db=d;for(int zz=0;zz<4;zz++){bl[sx][sy][tx][ty][fs][tw][zz][0]+=val[zz];bl[sx][sy][tx][ty][fs][tw][zz][1]+=low[zz];}if(!tw)bn[sx][sy][tx][ty][fs]+=mm;
             if(!q&&Es==2&&Et==2&&fs==1){int r=(si->k[0]?0:1),s=en[a]?0:2,l=en[a]?(p->S[p->set[a]].k[0]?0:1):(p->S[p->set[b]].k[0]?0:1);L*o=LN[tw][r][s+l];for(int zz=0;zz<4;zz++)o[zz]=raw[zz];o[4]=d;}}}}}
        free(wa);}}
      if(si->e>2)for(int tw=0;tw<2;tw++){free(z->y[tw]);free(z->m[tw]);z->n=0;}}
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int g=0;g<6;g++)for(int h=0;h<6;h++)for(int l=0;l<4;l++)if(bn[i][j][g][h][l]){fprintf(O,"B %s %d %d %d %d %d %d %ld",NAME[q],2*i,2*j,2*g,2*h,ep[q],l,bn[i][j][g][h][l]*mult[q]);for(int t=0;t<2;t++)for(int z=0;z<4;z++)for(int o=0;o<2;o++)ps(bl[i][j][g][h][l][t][z][o]*mult[q]*dp[q]);fputc('\n',O);}
    if(!q)for(int t=0;t<2;t++)for(int y=0;y<2;y++)for(int i=0;i<4;i++){fprintf(O,"L %d %d %d",t,y,i);for(int h=0;h<5;h++)ps(LN[t][y][i][h]);fputc('\n',O);} /* line y of the first layer against the line i&1 of the layer i>>1; twists; allowance */
    printf("kind %s largest error of an overlap: column %lld, blocks %lld\n",NAME[q],(long long)dm,(long long)db);fflush(stdout);
    for(int i=0;i<ns;i++)if(Y[i].n)for(int tw=0;tw<2;tw++){free(Y[i].y[tw]);free(Y[i].m[tw]);}
    for(int i=0;i<4;i++)free(X[i>>1][i&1]);free(P.p);free(P.m0);free(P.m1);free(P.fs);free(P.f);if(q)free(T.v);free(sn);free(fu);free(Y);}
  fprintf(O,"END %lld\n",(long long)EM9);fclose(O);return 0;}
