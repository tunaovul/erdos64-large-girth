// One ring exterior path between fixed terminals. Compile C++17 with assertions.
#ifdef NDEBUG
#error "The certificate requires assertions."
#endif
#include <array>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <map>
using namespace std;
constexpr int C=22,INF=10000000;
int scale=0,K,Q,mu,delta;
int baseUnit,baseDouble,extra;
using Row=array<int,C>;
struct Pair{int a,b;};
struct Site{int sym,id;Pair l,r;};
struct Tile{
    int m,s,rank,singles,doubles;
    int width,b,half;
    vector<Site> sites;
    void read(){
        int fee,cap;
        cin>>m>>s>>rank>>fee>>width>>cap;
        singles=2*rank-(612*rank-fee)/462; doubles=width+2*rank-singles;
        sites.resize(width);
        for(auto &v:sites){
            cin>>v.sym>>v.id>>v.l.a>>v.l.b>>v.r.a>>v.r.b;
            if(v.sym==1){++singles;--doubles;}
        }
        for(int j=0;j<width;++j)for(int i=0;i<4*j;++i){int unused;cin>>unused;}
        assert(cap==12*singles+7*doubles);
        b=3*m+s;half=m<=3?1:100;
    }
};
int mass[]={0,1,2,3,2},upper[]={0,3,7,15,15};
vector<Tile>Z;
vector<int> moves[C][13];

int cost(int l,int r,int a,int b){
    // l,r doubled lower, a,b upper. Return extra gain for an exit wrt port value.
    int T=2*min(l,r)-a-b+delta;
    int y=max(-11,(T-(T<0))/2);
    int z=max(-11,(T+(T>0))/2);
    return -302-2*scale-162*y-24*z;
}
using CacheKey=array<int,5>;
map<CacheKey,int> table;
int regional(int t,int l,int r,int a,int b){
    auto &h=Z[t];
    auto key=CacheKey{t,l,r,a,b};
    auto it=table.find(key);if(it!=table.end())return it->second;
    int M=h.singles+2*h.doubles;
    int min7=h.rank==1?max(0,2*h.doubles+3*M-31):0;
    int net=h.singles*baseUnit+h.doubles*baseDouble+min7*extra-Q*h.rank;
    Row add;
    int i=0,stop=0,prev=-1,q=0;
    for(auto p:h.sites){
        add[i++]=cost(4*(l+p.l.a),4*(r+p.r.a),a+p.l.b,b+p.r.b);
        if(prev!=p.id){q=0;prev=p.id;}q+=p.sym;stop=max(stop,q);
    }
    assert(i<C&&stop<C);
    int gain=INF;
    for(int d=0;d<=stop;++d){
        Row f{};int v=0,prev=-1,i=0;
        for(auto p:h.sites){
            if(p.id!=prev){fill(f.begin(),f.begin()+d+1,v);prev=p.id;}
            for(int j=d;j>=0;--j)f[j]=min(v+add[i],j>=p.sym?f[j-p.sym]:INF);
            v=f[d];++i;
        }
        gain=min(gain,v+184*d);
    }
    return table[key]=net+gain;
}
struct Ring{
    int M,S,k;
    Row seq;
    int simple(int x,int l,int r,int a,int b){
        int q=x==1?4:x==3?8:x==4?12:8;
        int base=x==1?baseUnit:x==2?baseDouble:-552;
        return base+min(0,cost(4*l+q,4*r+q,a+upper[x],b+upper[x]));
    }


    int best=INF,ctr=0,limit;
    void gen(int m,int rem,int depth){
        if(!m){
            int l=0,a=0,c=-1143;
            S=limit-rem;
            ++ctr;
            for(int i=0;i<depth;++i){
                int t=seq[i];auto&z=Z[t];
                int r=M-z.m-l,b=S-z.b-a;
                c+=t>=5?regional(t,l,r,a,b):simple(t,l,r,a,b);
                l+=z.m;a+=z.b;
            }
            best=min(best,c);return;
        }
        for(int t:moves[m][rem]){
            auto&z=Z[t];
            seq[depth]=t;
            gen(m-z.m,rem-z.s,depth+1);
        }
    }
};
int main(int argc,char**argv){
    K=314;Q=2100;mu=1000;baseUnit=656;baseDouble=122;extra=70;
    int n;cin>>n;assert(n==1066);Z.resize(n+5);for(int i=5;i<n+5;++i)Z[i].read();
    for(int i=1;i<=4;++i)Z[i]={mass[i],upper[i]-3*mass[i],0,0,0,1,upper[i],i==2?2:i==3?3:1,{}};
    for(int i=1;i<n+5;++i)
        for(int m=Z[i].m;m<C;++m)
            for(int s=Z[i].s;s<=12;++s)moves[m][s].push_back(i);
    int m,s;
    while(cin>>m>>s>>delta){
        table.clear();
        Ring f{};
        f.limit=63-3*m-s;
        for(f.M=17-m;f.M<=21-m&&3*f.M<=f.limit;++f.M){
            f.best=INF;f.ctr=0;
            f.gen(f.M,f.limit-3*f.M,0);
            assert(f.ctr>0&&f.best<INF);
            cout<<f.M<<" "<<m<<" "<<s<<" "<<delta<<" "<<f.best<<" "<<f.ctr<<endl;
        }
    }
}
