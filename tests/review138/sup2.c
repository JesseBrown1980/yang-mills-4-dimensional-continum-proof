/* Second program for the suprema of spin network states (Lemmas P and D of Review 132).  Integers only.
   Label sets of a periodic lattice of side 2 (2 or 3 directions), one per orbit of the symmetries, by energy.
   Lemma P is used without the average over permutations: a permutation of the strands inside a link only renames the pairings at one end.
   usage: sup2 directions energy            lines  R energy fluxes labels sets states bound(2^-20, rounded up)
          sup2 directions energy list       lines  S energy labels bound  for every label set up to that energy, in the order of sums2 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef int64_t L; typedef unsigned __int128 H;
static void stop(const char*s){fprintf(stderr,"sup2: REJECTED: %s\n",s);exit(1);}
static int D,NS,NL,EM,LIST;static int A[24],B[24];                       /* link l = D' x + d: from x to x^(1<<d) */
static int ord[24],done[24][3],nd[24];
static L dimm(const int*n,int m){L r[64]={1},w[64];int top=0;for(int i=0;i<m;i++)if(n[i]){memset(w,0,sizeof w);for(int j=0;j<=top;j++)if(r[j])for(int k=abs(j-n[i]);k<=j+n[i];k+=2)w[k]+=r[j];top+=n[i];if(top>60)stop("dimension");memcpy(r,w,sizeof r);}return r[0];}
static L at(const int*q,int s){int n[6],m=0;for(int l=0;l<NL;l++)if(A[l]==s||B[l]==s)n[m++]=q[l];return dimm(n,m);}
/* sum over the pairings of the strand ends, site by site, of 4^loops */
static int NE,end_[8][40],ne[8],bundle[80],other[80];static char used[80];static int sites[8],nsit;
static L pair(int s,L w){while(s<nsit){int z=sites[s],i=0;while(i<ne[z]&&used[end_[z][i]])i++;if(i<ne[z]){int x=end_[z][i];L t=0;used[x]=1;for(int j=i+1;j<ne[z];j++){int y=end_[z][j];if(used[y]||bundle[y]==bundle[x])continue;used[y]=1;if(other[x]==y)t+=pair(s,4*w);else{int a=other[x],b=other[y];other[a]=b;other[b]=a;t+=pair(s,w);other[a]=x;other[b]=y;}used[y]=0;}used[x]=0;return t;}s++;}return w;}
static L bound(const int*q){int n[24],a[24],b[24],m=0;H cl=1;for(int l=0;l<NL;l++)if(q[l]){n[m]=q[l];a[m]=A[l];b[m++]=B[l];}
  for(int go=1;go;){go=0;for(int s=0;s<NS&&!go;s++){int e[48],k=0;for(int i=0;i<m;i++){if(a[i]==s)e[k++]=i;if(b[i]==s)e[k++]=i;}if(k!=2)continue;go=1;int i=e[0],j=e[1];
      if(i==j){cl*=(H)(n[i]+1)*(n[i]+1);m--;n[i]=n[m];a[i]=a[m];b[i]=b[m];}else{if(n[i]!=n[j])stop("chain");int x=a[i]==s?b[i]:a[i],y=a[j]==s?b[j]:a[j];a[i]=x;b[i]=y;m--;n[j]=n[m];a[j]=a[m];b[j]=b[m];}}}
  if(!m)return(L)(cl<<20);
  H d=cl,even=1,odd=1,num=cl,den=1;for(int i=0;i<m;i++){d*=n[i]+1;if(((__builtin_popcount(a[i])^__builtin_popcount(b[i]))&1)==0)d*=n[i]+1;num*=n[i]+1;den<<=n[i];}
  L work=1;NE=nsit=0;memset(ne,0,sizeof ne);memset(used,0,sizeof used);for(int i=0;i<m;i++)for(int t=0;t<n[i];t++){if(NE>76)stop("ends");other[NE]=NE+1;other[NE+1]=NE;bundle[NE]=2*i;bundle[NE+1]=2*i+1;end_[a[i]][ne[a[i]]++]=NE;end_[b[i]][ne[b[i]]++]=NE+1;NE+=2;}
  for(int s=0;s<NS;s++)if(ne[s]){int v[48],k=0;for(int i=0;i<m;i++){if(a[i]==s)v[k++]=n[i];if(b[i]==s)v[k++]=n[i];}L z=dimm(v,k);if(!z)stop("site");if(__builtin_popcount(s)&1)odd*=z;else even*=z;int h=ne[s]/2;H c=1;for(int i=0;i<h;i++)c=c*2*(2*i+1)/(i+2);num*=c;for(int i=1;i<2*h;i+=2){den*=i;work*=i;if(work>4000000)work=4000000;}sites[nsit++]=s;}
  d*=even<odd?even:odd;L r=(L)(d<<20);if(d>>42)stop("size");
  if(work<4000000){L t=pair(0,1);H x=num;if((num>>60)||((H)t>>44))stop("size");x=(x*(H)t);if(x>>107)stop("size");x=(x<<20);x=(x+den-1)/den;if(x<(H)r)r=(L)x;}
  return r;}
static int G[400][24],ng;
static void group(void){int pm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};for(int p=0;p<6;p++){if(D==2&&pm[p][2]!=2)continue;for(int t=0;t<NS;t++)for(int f=0;f<NS;f++){int g[24];for(int x=0;x<NS;x++)for(int d=0;d<D;d++){int y=0;for(int k=0;k<D;k++)if(x>>k&1)y|=1<<pm[p][k];y^=t;if(f>>d&1)y^=1<<pm[p][d];g[D*x+d]=D*y+pm[p][d];}int i=0;while(i<ng&&memcmp(G[i],g,sizeof(int)*NL))i++;if(i==ng)memcpy(G[ng++],g,sizeof(int)*NL);}}}
typedef struct{int e,f;unsigned char h[16];L sets,states;H sum;}Row;static Row R[4000];static int nr;static L orb;
typedef struct{unsigned char k[8];int e;L v;}One;static One*O;static int no;
static void leaf(const int*q,int e){L st=1;for(int s=0;s<NS;s++)st*=at(q,s);if(!st)return;
  if(LIST){One z;z.e=e;for(int x=0;x<4;x++){z.k[x]=q[2*x];z.k[4+x]=q[2*x+1];}z.v=e?bound(q):1<<20;O=realloc(O,sizeof(One)*(no+1));O[no++]=z;return;}
  int same=0;for(int g=0;g<ng;g++){int c=0;for(int l=0;l<NL&&!c;l++)c=q[G[g][l]]-q[l];if(c<0)return;if(!c)same++;}
  orb++;L o=ng/same,v=bound(q);int f=0;for(int d=0;d<D;d++){int s=0;for(int x=0;x<NS;x++)if(x>>d&1)s+=q[D*x+d];f+=s&1;}unsigned char h[16]={0};for(int l=0;l<NL;l++)if(q[l])h[q[l]]++;
  int i=0;while(i<nr&&(R[i].e!=e||R[i].f!=f||memcmp(R[i].h,h,16)))i++;if(i==nr){if(nr==4000)stop("rows");R[nr].e=e;R[nr].f=f;memcpy(R[nr++].h,h,16);}R[i].sets+=o;R[i].states+=o*st;R[i].sum+=(H)o*v;}
static void walk(int i,int left,int*q){if(i==NL){if(!LIST&&left)return;leaf(q,EM-left);return;}int l=ord[i];for(int m=0;m<=left&&m<15;m++){q[l]=m;int ok=1;for(int j=0;j<nd[i]&&ok;j++)ok=at(q,done[i][j])>0;if(ok)walk(i+1,left-m,q);}q[l]=0;}
static int cmp(const void*a,const void*b){const One*x=a,*y=b;if(x->e!=y->e)return x->e<y->e?-1:1;return memcmp(x->k,y->k,8);}
int main(int ac,char**av){if(ac<3)stop("arguments");D=atoi(av[1]);EM=atoi(av[2]);LIST=ac>3;NS=1<<D;NL=D*NS;for(int x=0;x<NS;x++)for(int d=0;d<D;d++){A[D*x+d]=x;B[D*x+d]=x^(1<<d);}
  char seen[24]={0};int n=0;for(int s=0;s<NS;s++)for(int l=0;l<NL;l++)if(!seen[l]&&(A[l]==s||B[l]==s)){seen[l]=1;ord[n++]=l;}
  for(int s=0;s<NS;s++){int last=0;for(int i=0;i<NL;i++)if(A[ord[i]]==s||B[ord[i]]==s)last=i;done[last][nd[last]++]=s;}
  group();int q[24]={0};walk(0,EM,q);
  if(LIST){qsort(O,no,sizeof(One),cmp);for(int i=0;i<no;i++){printf("S %d ",O[i].e);for(int j=0;j<8;j++)printf("%d%s",O[i].k[j],j<7?",":"");printf(" %lld\n",(long long)O[i].v);}return 0;}
  L st=0,se=0;for(int i=0;i<nr;i++){printf("R %d %d ",R[i].e,R[i].f);for(int j=1;j<16;j++)if(R[i].h[j])printf("%d^%d,",j,R[i].h[j]);if(R[i].sum>>63)stop("sum");printf(" %lld %lld %lld\n",(long long)R[i].sets,(long long)R[i].states,(long long)R[i].sum);st+=R[i].states;se+=R[i].sets;}
  printf("N directions %d energy %d symmetries %d orbits %lld sets %lld states %lld\n",D,EM,ng,(long long)orb,(long long)se,(long long)st);return 0;}
