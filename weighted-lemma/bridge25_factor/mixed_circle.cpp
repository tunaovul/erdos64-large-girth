// One upper circle and at least one lower region. Compile C++17.
#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <limits>
#include <string>
using namespace std;
constexpr int NS=64,NT=22,INF=10000000;
using Row=array<int,NS>;
struct Pair {int a,b;};
struct Site {int symbol,id;Pair left,right;};
struct Region {
    int m,s,r,fee,width,cap;
    vector<Site> sites;
    vector<vector<Pair>> near,far;
    void read(){
        cin>>m>>s>>r>>fee>>width>>cap;
        sites.resize(width);
        for(auto &x:sites)cin>>x.symbol>>x.id>>x.left.a>>x.left.b>>x.right.a>>x.right.b;
        near.resize(width,vector<Pair>(width));far=near;
        for(int j=0;j<width;++j)for(int i=0;i<j;++i)
            cin>>near[i][j].a>>near[i][j].b>>far[i][j].a>>far[i][j].b;
        assert(cin.good());
    }
};
constexpr int mass[]={0,1,2,3,2},def[]={0,0,1,6,9};
constexpr int cub[]={0,306,-156,-662,-662},port[]={0,632,122,-480,-200};
vector<Region> tiles;
vector<int> nextid[NT][13];
struct Totals {
    int count=0,bad=0,raw=0,maxn=0,whole=0,splits=0,flags=0;
    int margin=INF;
};
struct Circle {
    int n,k,rank,S,M,base,cap;
    Row lo[NS],hi[NS],ai[NS],bi[NS];
    Row seq,start,symbol,identity,at,pa,pb,y,p[NS];
    Totals stats[5]{};
    void setup(){
        int shift=0;
        base=-162-1472;cap=-30;
        S=M=n=0;rank=1;
        for(int u=0;u<k;++u){
            auto &z=tiles[seq[u]];
            start[u]=n;pa[u]=M;pb[u]=S;
            assert(n+z.width<=NS);
            for(auto &x:z.sites){
                symbol[n]=x.symbol;identity[n]=x.id+shift;at[n++]=u;
            }
            shift+=NS;
            M+=z.m; S+=3*z.m+z.s;
            base+=z.fee-1472*z.r;rank+=z.r;cap+=z.cap-30*z.r;
        }
        start[k]=n;
        assert(M>=17&&M<=21&&S<=63&&n<=31);
    }
    void distances(){
        for(int i=0;i<n;++i)y[i]=-50;
        for(int j=0;j<n;++j){
            int u=at[j],t=j-start[u];
            auto &b=tiles[seq[u]];
            auto &e=b.sites[t];
            for(int i=0;i<j;++i){
                int v=at[i],r=i-start[v];
                auto &a=tiles[seq[v]];
                auto &f=a.sites[r];
                Pair x,z;
                if(u==v){
                    x=a.near[r][t];z=a.far[r][t];
                    z.a+=M-a.m;z.b+=S-3*a.m-a.s;
                } else {
                    x={f.right.a+e.left.a+pa[u]-pa[v]-a.m,
                       f.right.b+e.left.b+pb[u]-pb[v]-3*a.m-a.s};
                    z={f.left.a+e.right.a+M+pa[v]-pa[u]-b.m,
                       f.left.b+e.right.b+S+pb[v]-pb[u]-3*b.m-b.s};
                }
                if(!a.r&&!b.r){
                    int g=2*min(x.a,z.a)-2*f.right.a-2*e.left.a;
                    int h=max(x.b,z.b)-f.right.b-e.left.b;
                    lo[i][j]=lo[j][i]=max(0,g-(2*M-33));
                    hi[i][j]=hi[j][i]=h+63-S;
                    ai[i][j]=2*(x.a-f.right.a-e.left.a);
                    ai[j][i]=2*(z.a-f.left.a-e.right.a);
                    bi[i][j]=x.b-f.right.b-e.left.b;
                    bi[j][i]=z.b-f.left.b-e.right.b;
                }
                int w=4*min(x.a,z.a)-max(x.b,z.b)-1;
                p[i][j]=p[j][i]=w;
                int bound=(w+(w>0))/2;
                y[i]=max(y[i],bound);y[j]=max(y[j],bound);
            }
        }
    }
    void verify(const Row&v,unsigned absent=0)const{
        for(int i=0;i<n;++i)for(int j=0;j<i;++j)
            if(!(absent>>i&1)&&!(absent>>j&1))assert(v[i]+v[j]>=p[i][j]);
    }
    int payment(const Row&y,int J=0) const {
        int cost=base-162*J;
        for(int i=0;i<n;++i)cost+=min(port[symbol[i]],cub[symbol[i]]-162*y[i]);
        return cost;
    }
    int improved(const Row&y,int J=0)const{
        int cost=base-162*J;
        for(int u=0;u<k;++u){
            auto &z=tiles[seq[u]];
            int best=INF,stop=0;
            if(z.r){
                int run=0;
                for(int i=start[u];i<start[u+1];++i){
                    if(i==start[u]||identity[i]!=identity[i-1])run=0;
                    run+=mass[symbol[i]];stop=max(stop,run);
                }
            }
            assert(stop<24);
            for(int limit=0;limit<=stop;++limit){
                int a=0,prev=-1;
                int f[24]={0};
                for(int i=start[u];i<start[u+1];++i){
                    int w=symbol[i],r=mass[w];
                    if(identity[i]!=prev){
                        for(int z=0;z<=limit;++z)f[z]=a;
                        prev=identity[i];
                    }
                    int b=a+cub[w]-162*y[i];
                    for(int j=limit;j>=0;--j){
                        int q=f[j];
                        f[j]=min(b,j>=r?f[j-r]+port[w]:INF);
                        if(!z.r)f[j]=min(b,q+port[w]);
                    }
                    a=f[limit];
                }
                best=min(best,a+184*limit);
            }
            cost+=best;
        }
        return cost;
    }

    int priced(const Row&y,int J=0,unsigned fixed=0,unsigned absent=0)const{
        int cost=base-162*J;
        for(int u=-1;u<k;++u){
            if(u>=0&&!tiles[seq[u]].r)continue;
            int a=u<0?0:start[u],b=u<0?n:start[u+1];
            int t=0,stop=0,run=0,ec=63-S,sc=2*M-33;
            if(u>=0){
                auto&g=tiles[seq[u]];
                if(g.r>1){assert(!fixed&&!absent);return improved(y,J);}
                t=(612-g.fee)/462;
                int d=t;
                for(int i=a;i<b;++i){
                    if(i==a||identity[i-1]!=identity[i])run=0;
                    run+=mass[symbol[i]];stop=max(stop,run);d+=symbol[i]==2;
                }
                int m=b-a+2+d,q=m==5?4:8;
                ec=4*q-1-3*m-d;sc=2*m-2*q-1;
                assert(ec>=0&&sc>=0);
            }
            assert(stop<24);
            int best=-INF;
            for(int e:{0,46,208})for(int s:{0,116,324}){
                int C=min({370,46+s,162+e});
                int P=min(46,e);
                int raw=t*P-e*ec-s*sc;
                int save=INF;
                for(int limit=0;limit<=stop;++limit){
                    int z=0,prev=-1;
                    int f[24]={};
                    for(int i=a;i<b;++i){
                        if(u<0&&tiles[seq[at[i]]].r)continue;
                        int w=symbol[i],r=mass[w];
                        if(identity[i]!=prev){
                            for(int j=0;j<=limit;++j)f[j]=z;
                            prev=identity[i];
                        }
                        int act=z+cub[w]-162*y[i]+(w==2?C:0);
                        int loss=port[w]+(w==2?P:0);
                        if(fixed>>i&1)loss=INF;
                        if(absent>>i&1)act=INF;
                        for(int j=limit;j>=0;--j)f[j]=min(act,j>=r?f[j-r]+loss:u<0?f[j]+loss:INF);
                        z=f[limit];
                    }
                    save=min(save,z+184*limit);
                }
                best=max(best,raw+save);
            }
            cost+=best;
        }
        if(absent){
            int c=0,h=0;
            for(int a=0;a<2*k;++a){
                int u=a%k; Mask z=bit(start[u+1])-bit(start[u]);
                c=(z&~absent)?0:c+tiles[seq[u]].m;
                h=max(h,c);
            }
            cost+=184*h;
        }
        return cost;
    }
    int lower(Row&v,int mode){
        Row o{};
        for(int i=0;i<n;++i)o[i]=i;
        if(mode==0)sort(o.begin(),o.begin()+n,[&](int a,int b){return v[a]>v[b];});
        if(mode==1)reverse(o.begin(),o.begin()+n);
        for(int r=0;r<n;++r){
            int i=o[r],w=-80;
            for(int j=0;j<n;++j)if(i!=j)w=max(w,p[i][j]-v[j]);
            v[i]=w;
        }
        verify(v);
        return priced(v);
    }

    using Mask=unsigned; static_assert(numeric_limits<Mask>::digits==32);
    struct Bound { Mask bits;int need; };
    struct Quart { Mask bits; int a,b; };
    static Mask bit(int i){return Mask(1)<<i;}
    static int qmin(int s,int l,int g){
        if(g>64)return s-3;
        int c=min({20,2*l-2,max(65-g,2*l-40)});
        return s-3-max(0,c);
    }
    int rule(int i,int j,int t,int u,int z)const{
        int s=p[i][t]+p[j][u],w=p[i][u]+p[j][t],r=p[i][j]+p[t][u];
        if(max(s,w)<=z+3)return z;
        for(int h:{i,j,t,u})if(tiles[seq[at[h]]].r)return max(s,w)-3;
        int a=ai[i][j]+ai[t][u],b=ai[j][t]+ai[u][i];
        int A=bi[i][j]+bi[t][u],B=bi[j][t]+bi[u][i];
        int d=0;
        for(int h:{i,j,t,u})d+=symbol[h]==2?1:symbol[h]==4?2:0;
        int li=lo[i][t]+lo[j][u]-min(a,b)-d;
        int gi=hi[i][t]+hi[j][u]-max(A,B);
        int ln=lo[i][u]+lo[j][t]-a-d;
        int gn=hi[i][u]+hi[j][t]-A;
        int alt=min({max(s,w)-3,min(s,w),r+20});
        return max({qmin(s,li,gi),qmin(w,ln,gn),alt});
    }
    int sum(const Row&v,Mask bits)const{
        int total=0;
        for(;bits;bits&=bits-1)total+=v[__builtin_ctz(bits)];
        return total;
    }
    int split(int value,Mask fixedSites=0,Mask absent=0)const{
        assert(n<=31);
        Row init{};
        for(int i=0;i<n;++i)init[i]=(fixedSites>>i&1)?-6:(cub[symbol[i]]-port[symbol[i]]-161)/162;
        vector<Bound> pairs;
        vector<Quart> quart;
        for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
            if((bit(i)|bit(j))&absent)continue;
            int h=p[i][j]-init[i]-init[j];
            if(h>0)pairs.push_back({bit(i)|bit(j),h});
            for(int t=j+1;t<n;++t)for(int u=t+1;u<n;++u){
                if((bit(t)|bit(u))&absent)continue;
                int z=init[i]+init[j]+init[t]+init[u];
                int a=rule(i,j,t,u,z)-z,b=rule(j,t,u,i,z)-z;
                if(max(a,b)>0)quart.push_back({bit(i)|bit(j)|bit(t)|bit(u),a,b});
            }
        }
        vector<pair<int,Mask>> sides;
        for(int i=0;i<k;++i)for(int j=i+1;j<k;++j){
            Mask side=bit(start[j])-bit(start[i]);
            int score=0;
            for(auto [bits,h]:pairs)if(__builtin_popcount(bits&side)!=1)score+=h;
            sides.emplace_back(score,side);
        }
        sort(sides.begin(),sides.end());
        vector<Bound> fixed,work;
        for(auto [score,side]:sides){
            if(score>sides[0].first+10)break;
            fixed.clear();
            for(auto [bits,a,b]:quart){
                Mask m=bits&side;
                if(__builtin_popcount(m)!=2)continue;
                int h=(m&((bits&-bits)|(Mask(1)<<(31-__builtin_clz(bits)))))?a:b;
                if(h>0)fixed.push_back({bits,h});
            }
            for(int J:{10,8,6,12,4,2,0}){
                work=fixed;
                for(auto [bits,h]:pairs){
                    int c=h-J*(__builtin_popcount(bits&side)==1);
                    if(c>0)work.push_back({bits,c});
                }
                Row y=init;
                while(work.size()){
                    Row hits{};
                    for(auto [bits,h]:work)for(;bits;bits&=bits-1)hits[__builtin_ctz(bits)]++;
                    int i=max_element(hits.begin(),hits.end())-hits.begin();
                    ++y[i];
                    int len=0;
                    for(auto [bits,h]:work){
                        int c=h-!!(bits&bit(i));
                        if(c>0)work[len++]={bits,c};
                    }
                    work.resize(len);
                }
                int v=absent||fixedSites?priced(y,J,fixedSites,absent):improved(y,J);
                if(!absent&&!fixedSites&&v<0&&v>value)v=priced(y,J);
                if(v>value)value=v;
                if(v>=0){
                    for(auto [bits,h]:pairs)assert(sum(y,bits)+J*(__builtin_popcount(bits&side)==1)>=h+sum(init,bits));
                    for(auto [bits,h]:fixed)assert(sum(y,bits)>=h+sum(init,bits));
                    // Re-evaluate all selected inequalities, including non-positive bounds.
                    for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
                        Mask q=bit(i)|bit(j);
                        if(q&absent)continue;
                        assert(y[i]+y[j]+J*(__builtin_popcount(q&side)==1)>=p[i][j]);
                        for(int t=j+1;t<n;++t)for(int u=t+1;u<n;++u){
                            Mask v=q|bit(t)|bit(u);
                            if((v&absent)||__builtin_popcount(v&side)!=2)continue;
                            int z=sum(y,v);
                            assert(((side&(bit(i)|bit(u)))?rule(i,j,t,u,z):rule(j,t,u,i,z))<=z);
                        }
                    }
                    return value;
                }
            }
        }
        return value;
    }

    int enumerate_flags(int value,Mask fixed,Mask absent,Mask& failure){
        Mask bits=bit(n)-1-absent;
        if(__builtin_popcount(bits)<2)return 0;
        Row f{};
        for(int i=0;i<n;++i)if(bits>>i&1){
            f[i]=-70;
            for(int j=0;j<n;++j)if((bits>>j&1)&&j!=i){
                int w=p[i][j];
                f[i]=max(f[i],(w+(w>0))/2);
            }
        }
        Row order{};
        for(int i=0;i<n;++i)order[i]=i;
        sort(order.begin(),order.begin()+n,[&](int a,int b){return f[a]>f[b];});
        for(int pos=0;pos<n;++pos){
            int i=order[pos]; if(!(bits>>i&1))continue;
            f[i]=-70;
            for(int j=0;j<n;++j)if((bits>>j&1)&&j!=i)f[i]=max(f[i],p[i][j]-f[j]);
        }
        verify(f,absent);
        value=max(value,priced(f,0,fixed,absent));
        if(value>=0)return value;
        if(bits==fixed){failure=bits;return split(value,fixed,absent);}
        Mask next=0;
        for(int i:order)if((bits^fixed)>>i&1){next=bit(i);break;}
        int a=enumerate_flags(value,fixed|next,absent,failure);
        if(a<0)return a;
        return min(a,enumerate_flags(value,fixed,absent|next,failure));
    }
    void test(int l){
        auto &z=stats[l];
        ++z.count;setup();
        z.maxn=max(z.maxn,n);
        z.whole+=cap<0&&rank>=6;
        distances();verify(y);
        int value=payment(y);
        if(value<0){
            ++z.raw;value=improved(y);
            if(value<0)value=priced(y);
            for(int mode=0;mode<3&&value<0;++mode){
                Row f=y;
                value=max(value,lower(f,mode));
            }
        }
        if(value<0){++z.splits;value=split(value);}
        Mask failure=0;
        if(value<0){++z.flags;value=enumerate_flags(value,0,0,failure);}
        if(value<0){
            if(z.bad<5){
                cout<<"bad "<<M<<" "<<l<<" "<<value<<" "<<n<<" "<<S<<" "<<failure<<" ";
                for(int u=0;u<k;++u)cout<<seq[u]<<".";
                cout<<"\n";
            }
            ++z.bad;
        }
        z.margin=min(z.margin,value);
    }
    void enumerate(int m,int s,int low,int depth,int l){
        if(m==0){
            for(int i=1;i<depth;++i)if(seq[i]==low){
                for(int j=0;j<depth;++j){
                    int t=seq[(i+j)%depth];
                    if(t<seq[j])return;
                    if(t>seq[j])break;
                }
            }
            k=depth;
            assert(l>=1&&l<=4);
            test(l);
            return;
        }
        for(int i:nextid[m][s]){
            if(i>=5&&i<low)continue;
            if(!depth&&i<5)continue;
            seq[depth]=i;
            enumerate(m-tiles[i].m,s-tiles[i].s,depth?low:i,depth+1,l+(i>=5));
        }
    }
};
int main(){
    int count;cin>>count;
    tiles.resize(count+5);
    for(int i=5;i<int(tiles.size());++i)tiles[i].read();
    for(int i=1;i<=4;++i){
        int a=i==3?2:i==4?3:mass[i], b=3*mass[i]+def[i];
        tiles[i]={mass[i],def[i],0,0,1,i==1?12:i==2?7:0,{{i,0,{a,b},{a,b}}},{},{}};
    }
    for(int i=1;i<int(tiles.size());++i)
        for(int m=tiles[i].m;m<NT;++m)
            for(int s=tiles[i].s;s<=12;++s)nextid[m][s].push_back(i);
    for(int m=17;m<=21;++m){
        Circle g{};
        g.enumerate(m,63-3*m,5,0,0);
        for(int i=1;i<=4;++i){
            auto z=g.stats[i];
            cout<<"mass "<<m<<" U "<<i<<" count "<<z.count<<" raw "<<z.raw<<" splits "<<z.splits<<" flags "<<z.flags<<" bad "<<z.bad<<" max "<<z.maxn<<" whole "<<z.whole<<" margin "<<z.margin<<endl;
            assert(!z.bad&&!z.whole);
        }
    }
}
