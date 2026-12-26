// Local two-high test for ISOLATED.md. No quotient graphs are generated.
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
    Row b{}, a{}, left{}, right{}, slots{}, partner{}, cap{}, rate{};
    int p[4][2]{}, both[4]{};
    int worst = 100000, base_min = 100000;
    int64_t diagrams = 0, masks = 0, failures = 0, control = 0;
    bool high(int i) const {return i==0 || i==g;}
    // Each pair of opposite ordinary positions has four other ordinary steps
    // in either direction, ignoring highs.
    void setup() {
        int k = 0;
        for(int i=0; i<10; ++i) if(!high(i)) slots[k++] = i;
        assert(k==8);
        for(int j=0; j<4; ++j) {
            int u=slots[j], v=slots[j+4];
            p[j][0]=u; p[j][1]=v;
            partner[u]=v; partner[v]=u;
        }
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
    void check() {
        ++diagrams;
        assert(phi(0,g)>=10);
        for(int k=0; k<8; ++k) {
            int i=slots[k];
            cap[i]=min({4,phi(i,0),phi(i,g)});
            for(int m=0; m<k; ++m) {
                int j=slots[m];
                if(partner[i]!=j) assert(phi(i,j)>=8);
            }
        }
        for(int k=0; k<4; ++k) {
            int i=p[k][0], j=p[k][1];
            both[k]=min({2,phi(i,j),cap[i]+cap[j]-4});
            rate[i]=cap[i]-2;
            rate[j]=both[k]-rate[i];
            assert(rate[i]+2<=cap[i] && rate[j]+2<=cap[j]);
            assert(rate[i]+rate[j]<=phi(i,j));
        }
        // Units below are quarters of a price point.
        for(int m=0; m<256; ++m) {
            int mask=direction==1 ? m : 255-m;
            ++masks;
            int gain=1, direct=81, full=0, loss=1;
            for(int k=0; k<8; ++k) {
                int i=slots[k];
                if((mask>>k)&1) {
                    --gain;
                    if(b[i]==7) direct+=7;
                } else {
                    gain+=2*a[i]-b[i];
                    if(b[i]==8) direct+=17;
                    if(a[i]==3) direct+=56;
                    loss=max(loss,a[i]);
                }
            }
            for(int k=0; k<4; ++k) {
                int s=(mask>>k)&1, t=(mask>>(k+4))&1;
                if(s && t) {
                    ++full;
                    gain+=both[k]+2;
                } else if(s || t) gain+=cap[p[k][t]];
            }
            int value=direct+24*gain;
            base_min=min(base_min,value);
            value+=8*loss;
            worst=min(worst,value);
            failures+=value<=131;
            // Underpay every full pair to test the rejection branch.
            control+=(value-24*full<=131);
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
int main(int argc,char** argv) {
    assert(argc==2);
    int d=stoi(argv[1]);
    assert(d==1 || d==-1);
    cout<<"order "<<d<<"\nshort_arm diagrams masks before_loss final failures control\n";
    int64_t positives=0;
    for(int u=1; u<=3; ++u) {
        int l=d==1 ? u : 4-u;
        Run r{d,l+1};
        r.setup();
        r.generate(0);
        cout<<l<<" "<<r.diagrams<<" "<<r.masks<<" "<<r.base_min<<" "<<r.worst<<" "<<r.failures<<" "<<r.control<<"\n";
        assert(r.failures==0 && r.masks==256*r.diagrams);
        positives+=r.control;
    }
    assert(positives>0);
}
