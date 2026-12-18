// Optional integer-only fast path for the same shifted Gram test as upper.py.
// Input is two little-endian arrays of 240^2 signed int64 entries, real then imaginary.
// Checked limits: |entries| < 2^46 and |factor components| < 2^50. A dot or
// residual has magnitude below 2^111, and each row sum is below 2^121.
#include <cstdint>
#include <iostream>
#include <stdexcept>

namespace {
using I = __int128;
using S = std::int64_t;
constexpr int n=240;
constexpr I shift=I(1)<<48, tau=I(1)<<60;
S ar[n][n],ai[n][n],lr[n][n],li[n][n];
I sums[n];
I mag(I a){return a<0?-a:a;}
void require(bool value){if(!value) throw std::runtime_error("rejected");}
S bounded(I a){
    require(mag(a)<(I(1)<<50));
    return S(a);
}
S root(I x){
    require(x>0 && x<(I(1)<<100));
    I lo=0, hi=I(1)<<50;
    while(hi-lo>1){
        I mid=(lo+hi)/2;
        if(mid*mid<=x) lo=mid;
        else hi=mid;
    }
    return bounded(lo);
}
S near_div(I a,I b){
    require(b>0);
    I v=2*a+b, d=2*b;
    return bounded(v/d - I(v%d<0));
}
void check(){
    const unsigned int endian=1;
    require(*reinterpret_cast<const unsigned char*>(&endian)==1);
    std::cin.read(reinterpret_cast<char*>(ar),sizeof ar);
    std::cin.read(reinterpret_cast<char*>(ai),sizeof ai);
    require(bool(std::cin) && std::cin.peek()==std::char_traits<char>::eof());
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        require(mag(ar[i][j])<(I(1)<<46) && mag(ai[i][j])<(I(1)<<46));
        require(ar[i][j]==ar[j][i] && ai[i][j]==-I(ai[j][i]));
    }
    // Solve for one column, then check the corresponding residual entries.
    for(int j=0;j<n;j++){
        for(int i=j;i<n;i++){
            I x=shift*ar[i][j]-(i==j?tau:0),y=shift*ai[i][j];
            for(int k=0;k<j;k++){
                const I a=lr[i][k],b=li[i][k],c=lr[j][k],d=li[j][k];
                x-=a*c+b*d;
                y-=b*c-a*d;
            }
            if(i==j) lr[j][j]=root(x);
            else{
                lr[i][j]=near_div(x,lr[j][j]);
                li[i][j]=near_div(y,lr[j][j]);
            }
            x-=I(lr[i][j])*lr[j][j];
            y-=I(li[i][j])*lr[j][j];
            I err=mag(x)+mag(y);
            sums[i]+=err;
            if(i!=j) sums[j]+=err;
        }
    }
    for(I a:sums) require(a<tau);
}
}
int main(){
    try{check(); std::cout<<"PD\n"; return 0;}
    catch(const std::exception&){return 1;}
}
