// Local two-high test for BALANCED.md. No quotient graphs are generated.
// Compile with assertions enabled, standard C++17. Run with directions 1, -1.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
using namespace std;
using Row = array<int, 10>;
struct Run {
    int direction, g, n8 = 0, soft = 0;
    Row b{}, a{}, left{}, right{}, slots{};

    int worst = 100000, base_min = 100000;
    int64_t diagrams=0, masks=0, special=0, regroup=0, controls=0;
    bool high(int i) const {return i==0 || i==g;}
    void setup() {
        int k = 0;
        for(int i=0; i<10; ++i) if(!high(i)) slots[k++] = i;
        assert(k==8);
        for(int i: {0,g}) b[i]=a[i]=left[i]=right[i]=1;
    }
    int phi(int i,int j) const {
        // Compute both complete route intervals, with the external turn at each end.
        int lo=100, hi=0;
        for(int d: {direction,-direction}) {
            int l=d>0 ? right[i]+left[j] : left[i]+right[j];
            int r=b[i]+b[j];
            for(int v=(i+d+10)%10; v!=j; v=(v+d+10)%10) {
                l+=a[v]; r+=b[v];
            }
            lo=min(lo,l); hi=max(hi,r);
        }
        return 1+hi-2*lo;
    }
    int D[10][10]{}, J=0;
    Row q{},ex{},cut{},hh{};
    long long hard=0,cases=0;
    int mins[5]={9999,9999,9999,9999,9999};
    int misses[5]={};
    // Greedy certificate for one orientation. Skip the whole replacement on failure.
    int fund(int h,int old) {
        const int other=5-h;
        Row p0{};
        int cert=old+2-J;
        for(int i=0;i<10;i++)if(ex[i] && !cut[i]) {
            p0[i]=-q[i];
            cert-=q[i];
            if(hh[i]==other && 1-D[i][h]>J+q[i])return 0;
        }
        for(int i=1;i<5;i++)if(cut[i])cert+=D[i][i+5]+2;
        for(int i=0;i<10;i++)if(ex[i] && !cut[i] && hh[i]==h) {
            const int op=(i+5)%10;
            int best=D[i][other];
            for(int j=0;j<10;j++)if(ex[j] && !cut[j] && hh[j]==other && j!=op)
                best=min(best,D[i][j]+q[j]);
            best+=J-1-max(0,2*J-3);
            best=min(best,D[i][h]);
            for(int j=0;j<10;j++)if(ex[j] && !cut[j] && hh[j]==h && i!=j)
                best=min(best,D[i][j]-p0[j]);
            if(ex[op]) {
                int lift=max(0,1-D[i][op]-J-q[i]-q[op]);
                if(best+q[i]+lift<0)return 0;
                int c=(best+q[i]+lift)/2;
                cert+=c-lift;
                p0[i]=2*c-q[i]-lift;
            } else {
                cert+=best+q[i];
                p0[i]=best;
            }
        }
        return max(0,cert);
    }
    void check() {
        ++diagrams;
        for(int i=0;i<10;i++)for(int k=i+1;k<10;k++)
            D[i][k]=D[k][i]=phi(i,k);
        J=max(1,1-D[0][5]);
        for(int h:{0,5})for(int d:{-1,1}) {
            int i=(h+d+10)%10, j=(h+2*d+10)%10;
            hh[i]=hh[j]=h;
            q[i]=2*(d>0 ? left[i]:right[i])-b[i];
            int ext=2*(d>0 ? left[j]:right[j])-b[j];
            q[j]=ext+max(2*a[i]-b[i],2*(d>0?right[i]:left[i])-b[i]-1-q[i]);
        }
        for(int m=0;m<256;m++) {
            ++masks;
            int mask=direction==1 ? m:255-m;
            int old=0, direct=81, loss=0, avail=0;
            Row leftdrop{},rightdrop{};
            for(int k=0;k<8;++k) {
                int i=slots[k];
                ex[i]=(mask>>k)&1;
                if(ex[i]) {
                    --old;
                    if(b[i]==7)direct+=7;
                    leftdrop[i]=4-left[i]; rightdrop[i]=4-right[i];
                } else {
                    old+=2*a[i]-b[i];
                    if(b[i]==8)direct+=17;
                    if(a[i]==3)direct+=56;
                    leftdrop[i]=rightdrop[i]=a[i];
                }
            }
            for(int i=0;i<10;++i)loss=max(loss,leftdrop[i]+rightdrop[(i+1)%10]);
            direct+=8*loss;
            if(direct>131) continue;
            ++hard;
            for(int i=1;i<=4;++i)if(ex[i] && ex[i+5])avail|=1<<(i-1);
            for(int z=0;z<16;z++) {
                int zs=direction==1 ? z:15-z;
                if(zs&~avail)continue;
                ++cases;
                int qz=0;
                for(int i=1;i<=4;++i)qz+=(cut[i]=cut[i+5]=(zs>>(i-1))&1);
                int f=fund(0,old),g0=fund(5,old);
                int value=direct+6*(f+g0);
                if(value<=131) ++controls; // negative test with both rescue rules disabled
                if(value<=131 && mask==255 && zs==9) {
                    ++regroup;
                    Row saveq=q, saveh=hh;
                    for(int i:{3,8}) {
                        int j=i-1, k=i-2;
                        hh[i]=i-3;
                        int mid=2*a[j]-b[j]+2*a[k]-b[k];
                        int side=2*right[j]-b[j]-1-q[j];
                        q[i]=2*left[i]-b[i]+max(mid,side);
                    }
                    f=fund(0,old);g0=fund(5,old);
                    value=direct+6*(f+g0);
                    q=saveq;hh=saveh;
                }
                if(value<=131 && mask==255 && zs==15) {
                    ++special;
                    // Near pairs are crossing paths. Charge -6 on each path.
                    // Far pairs are placed at one vertex each as separate blocks.
                    int gain=old+12+D[2][7]+2+D[3][8]+2;
                    value=direct+24*gain;
                }
                mins[qz]=min(mins[qz],value);
                if(value<=131) {
                  if(misses[qz]<4){
                    for(int i=0;i<10;i++)if(!high(i))cout<<b[i]<<a[i]<<left[i]<<right[i]<<" ";
                    cout<<"mask "<<mask<<" zs "<<zs<<" base "<<direct<<" orient "<<f<<" "<<g0<<" value "<<value<<"\n";
                  }
                  ++misses[qz];
                }
            }
        }
    }
    void generate(int k) {
        if(k==8) {check();return;}
        int i=slots[direction==1 ? k : 7-k];
        // 7 hard, 8 hard in both orientations, 7 soft in both, 8 soft.
        for(int j=0; j<6; ++j) {
            int c=direction==1 ? j : 5-j;
            int eight=(c==1 || c==2 || c==5);
            int defect=c>=3;
            if(n8+eight>5 || soft+defect>1) continue;
            b[i]=7+eight; a[i]=4-defect;
            left[i]=3+(c==2 || c==4 || c==5);
            right[i]=3+(c==1 || c==3 || c==5);
            n8+=eight; soft+=defect;
            generate(k+1);
            n8-=eight; soft-=defect;
        }
    }
};
int main(int argc,char** argv){
 assert(argc==2);
 int d=stoi(argv[1]); assert(d==1||d==-1);
 Run r{d,5};r.setup();r.generate(0);
 cout<<d<<" "<<r.diagrams<<" "<<r.masks<<" "<<r.hard<<" "<<r.cases<<"\n";
 cout<<"controls "<<r.controls<<" regroup "<<r.regroup<<" two_paths "<<r.special<<"\n";
 assert(r.controls>0 && r.regroup && r.special);
 for(int i=0;i<5;i++){
    cout<<i<<" minimum "<<r.mins[i]<<" failing "<<r.misses[i]<<"\n";
    assert(r.misses[i]==0);
 }
}
