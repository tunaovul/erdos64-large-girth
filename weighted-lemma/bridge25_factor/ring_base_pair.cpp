// One class is a ring, anchored at a shared exterior edge. Compile C++17 with assertions.
#include <array>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <map>
using namespace std;
constexpr int C=22,INF=10000000;
int scale=0,K,Q,mu,maxwidth;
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
struct Tot {
    int count=0;
    int margin=INF,k=0;
    Row seq;
    void record(int v,int len,const Row&r){
        ++count;if(v>=margin)return;
        margin=v;k=len;seq=r;
    }
    void log(){
        cout<<count<<" "<<margin<<" ";
        for(int i=0;i<k;++i)cout<<seq[i]<<".";
        cout<<endl;
    }
};
int mass[]={0,1,2,3,2},upper[]={0,3,7,15,15};
vector<Tile>Z;
vector<int> moves[C][13];
Tot best[5][5];
int cost(int l,int r,int a,int b,int shift=0){
    // l,r doubled lower, a,b upper. Return extra gain for an exit wrt port value.
    auto H=[](int l,int r,int a,int b){
        return min(2*l,l+r-4)-a-b;
    };
    int T=min(H(l,r,a,b),H(r,l,b,a))+shift;
    int y=max(-11,(T-(T<0))/2);
    int z=max(-11,(T+(T>0))/2);
    // Actual coefficient -302.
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

    int refined(const Row&full,int u,int v){
        int adj=-Q+(1472-186+2*K)/2;
        int room=63-S,soft=2*M-33;
        assert(0<=room&&room<=12&&soft>=0&&soft<=9);
        int f[13][10]{};
        int l=0,a=0;
        for(int i=0;i<k;++i){
            int t=seq[i];auto&x=Z[t];
            bool shared=i<=u||i>=v;
            int r=M-l-x.m,b=S-a-x.b;
            if(t==1)adj+=shared?baseUnit/2:full[i];
            if(t==3||t==4)adj+=shared?-552:full[i];
            if(t>=5)adj+=shared?(5*baseUnit-Q)/2:full[i];
            if(t==2){
                auto H=[&](int p,int q,int e){
                    return cost(4*l+2*p,4*r+2*q,a+7+e,b+7+e);
                };
                int z[2][2]={{H(3,3,0),min(H(4,3,0),H(3,4,0))},
                    {min(H(4,3,1),H(3,4,1)),H(4,4,1)}};
                for(int h=room;h>=0;--h)for(int j=soft;j>=0;--j){
                    int c=INF;
                    for(int e=0;e<=min(h,1);++e)for(int p=0;p<=min(j,1);++p){
                        int P=baseDouble+(1-e)*extra;
                        c=min(c,f[h-e][j-p]+(shared?P/2:P+min(0,z[e][p])));
                    }
                    f[h][j]=c;
                }
            }
            l+=x.m;a+=x.b;
        }
        return adj+f[room][soft];
    }
    void test(){
        Row full,shared,loss;
        int uncut=-Q+(1472-186+2*K)/2;
        int l=0,a=0;
        for(int i=0;i<k;++i){
            int t=seq[i];
            auto&z=Z[t];
            int r=M-z.m-l,b=S-z.b-a;
            full[i]=t>=5?regional(t,l,r,a,b):simple(t,l,r,a,b);
            shared[i]=t==1?baseUnit/2:t==2?baseDouble/2:t==3||t==4?-552:(5*baseUnit-Q)/2;
            loss[i]=full[i]-shared[i];
            uncut+=full[i];
            l+=z.m;a+=z.b;
        }
        Row cap;cap.fill(INF);
        int d=0,c=0;
        for(int i=0;i<1;++i){
            auto &x=Z[seq[i]];
            c+=loss[i];
            int z=c;
            for(int j=k-1,D=d+x.half;j>i&&D<9;--j){
                auto &y=Z[seq[j]];
                z+=loss[j];int f=D+y.half;
                if(f<=8&&(maxwidth==4||seq[0]!=2||seq[k-1]!=2)){
                    int v=uncut-z;
                    if(v<1400)v=refined(full,i,j);
                    int demand=0;
                    for(int p=0;p<k;++p)if(p<=i||p>=j)
                        demand+=seq[p]==2?1:seq[p]==3||seq[p]==4?6:0;
                    for(int m=17;m<=21;++m)
                        if(f<=M+m-33&&3*m+demand<=63)cap[m]=min(cap[m],v);
                }
                if(y.rank)break;
                D+=2*y.m;
            }
            if(x.rank)break;d+=2*x.m;
        }
        for(int m=17;m<=21;++m){
            int v=cap[m];
            if(v<INF)best[M-17][m-17].record(v,k,seq);
        }
    }
    void gen(int m,int s,int depth){
        if(m==0){
            if(depth<2)return;
            k=depth;S=63-s;
            test();return;
        }
        for(auto t:moves[m][s]){
            auto &z=Z[t];
            if(!depth&&z.half>4)continue;
            if(m==z.m&&z.half>4)continue;
            seq[depth]=t;
            gen(m-z.m,s-z.s,depth+1);
        }
    }
};
int main(int argc,char**argv){
    assert(argc==2);
    maxwidth=stoi(argv[1]);scale=0;K=314+scale;Q=1472+2*K;mu=1000-2*scale;
    baseUnit=656+4*scale/5;baseDouble=122+7*scale/15;extra=70+scale/15;
    int n;cin>>n;assert(n==1066);Z.resize(n+5);for(int i=5;i<n+5;++i)Z[i].read();
    for(int i=1;i<=4;++i)Z[i]={mass[i],upper[i]-3*mass[i],0,0,0,1,upper[i],i==2?2:i==3?3:1,{}};
    for(int i=1;i<n+5;++i)
        for(int m=Z[i].m;m<C;++m)
            for(int s=Z[i].s;s<=12;++s)moves[m][s].push_back(i);
    for(int m=17;m<=21;++m){
        Ring r{};r.M=m;
        r.gen(m,63-3*m,0);
        for(int h=17;h<=21;++h){cout<<m<<" "<<h<<" ";best[m-17][h-17].log();}
    }
    int target[]={-495,maxwidth==4?-369:-229,-83,1047,1047};
    assert(maxwidth==4||maxwidth==3);
    for(int a=0;a<5;++a)for(int b=0;b<5;++b)if(a+b){
        assert(best[a][b].count);
        assert(best[a][b].margin>=target[a]);
    }
    assert(!best[0][0].count);
    cout<<"verified ring bounds, mode "<<maxwidth<<endl;
}
