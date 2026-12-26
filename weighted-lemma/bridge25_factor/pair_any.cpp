// One class of rank at least two, anchored at a shared exterior edge. Compile C++17 with assertions.
#include <array>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <map>
using namespace std;
constexpr int C=22,INF=10000000;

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

#include <fstream>
#include <unordered_map>
#include <set>
#include <tuple>
using U=unsigned long long;
constexpr int MAX=58,D=16;
constexpr int UNIT=656,DOUBLE=122,LOSS=2100,PLUS=70,PENTA=590;
static U bit(int v){return U(1)<<v;}
static int first(U v){return __builtin_ctzll(v);}
int charge(int T){
    int y=max(-11,(T-(T<0))/2);
    int z=max(-11,(T+(T>0))/2);
    return -302-162*y-24*z;
}
int payment(Tile &h,int l,int r,int upper,int alt,int mode){
    int M=h.singles+2*h.doubles;
    int min7=h.rank==1?max(0,2*h.doubles+3*M-31):0;
    int net=h.singles*UNIT+h.doubles*DOUBLE+min7*PLUS-LOSS*h.rank;
    Row add;
    int i=0,stop=0,prev=-1,q=0;
    for(auto p:h.sites){
        int a=4*(l+p.l.a),b=4*(r+p.r.a);
        add[i++]=charge(min({2*a,2*b,a+b-4})-max(upper+p.l.b+p.r.b,alt+2*min(p.l.b,p.r.b)));
        if(prev!=p.id){q=0;prev=p.id;}q+=p.sym;stop=max(stop,q);
    }
    assert(i<C&&stop<C);
    if(mode==2)return net+184*stop;
    int gain=INF;
    for(int d=0;d<=stop;++d){
        Row f{};int v=mode?INF:0,prev=-1,i=0,inactive=0,known=0;
        for(auto p:h.sites){
            if(p.id!=prev){fill(f.begin(),f.begin()+d+1,v);prev=p.id;known=max(known,inactive);inactive=0;}
            for(int j=d;j>=0;--j)f[j]=min(min(v,max(known,inactive)<=d?0:INF)+add[i],j>=p.sym?f[j-p.sym]:INF);
            inactive+=p.sym;v=f[d];++i;
        }
        gain=min(gain,v+184*d);
    }
    return net+gain;
}
struct Regional{
    int m,s;
    vector<Tile> data;
    unordered_map<int,int> table;
    int get(int l,int r,int b,int alt,int mode){
        assert(l>=0&&l<C&&r>=0&&r<C&&b>=0&&b<64&&alt>=0&&alt<256);
        if(l>r)swap(l,r);
        int key=(((l*C+r)*64+b)*256+alt)*3+mode;
        auto it=table.find(key);if(it!=table.end())return it->second;
        int v=INF;
        for(auto &t:data)v=min(v,payment(t,l,r,b,alt,mode));
        return table[key]=v;
    }
};
map<pair<int,int>,Regional> regs;
struct Cycle{
    int M=0,B=0,cap=0;
    U mask=0;
    vector<int> p;
    int L[MAX];
};
struct Item{
    U bits,use=0;
    int type,fee,m=0,b=0,lo=0;
    bool shared=false,force=false,cut=false; int cont=-1;
    Regional *region=nullptr;
    struct Occ{int j,l,r,others,alt;};
    vector<Occ> occ;
    int loss(int j)const{return int((use>>(4*j))&15);}
    int price(U low,int mode=0)const{
        if(mode==2)return region?region->get(0,0,0,0,2):fee;
        int ans=-INF;
        if(!force)for(auto o:occ){
            int delta=max(0,int((low>>(4*o.j))&15)-loss(o.j));
            int S=max(o.others+delta,o.alt);
            if(region)ans=max(ans,region->get(o.l,o.r,o.others+delta,o.alt,mode));
            else {
                int l=4*o.l+lo,r=4*o.r+lo;
                int T=min({2*l,2*r,l+r-4})-S-2*b;
                if(type==7)T=min(T,l+r-6-S-2*b);
                ans=max(ans,fee+min(mode?INF:0,charge(T)));
            }
        }
        if(force||occ.empty()){
            assert(!region||force);
            ans=region?PENTA:fee;
        }
        if(shared)ans=min(ans,region?PENTA:fee>0?fee/2:fee);
        return ans;
    }
};
struct Key{
    U a,b;
    bool operator==(Key x)const{return a==x.a&&b==x.b;}
};
struct Hash{
    size_t operator()(Key x)const{return x.a^(x.b*11400714819323198485ull);}
};
constexpr U GUARD=0x8888888888888888ull;
bool fits(U a,U b){
    // a<=b coordinatewise on 16 nibbles.
    U rem=(b|GUARD)-(a&~GUARD);
    return !((~b&a&GUARD)|(~rem&~(b^a)&GUARD));
}
struct Frame{
    int i,r,n,u,k,w[MAX],deg[MAX];
    U nbr[MAX]{},used=0,deg2=0,core=0,universal=0;
    Cycle c[D];
    int A,B,root,ceiling,partner=21,wa=0,wb=0;
    vector<pair<int,int>> anchors;
    vector<int> order;
    vector<Item> items;
    vector<int> options[MAX];
    vector<int> prices,active,inactive;
    int adj;
    U high,low,room;
    unordered_map<Key,pair<int,int>,Hash> mem;
    void read(istream &in){
        in>>i>>r>>n>>u>>k;k+=u;
        assert(n<MAX&&k<=D);
        for(int v=0;v<n;++v)in>>w[v];
        for(int j=0;j<k;++j){
            auto &h=c[j];int l;in>>l;h.p.resize(l);
            for(int &v:h.p){
                in>>v;h.mask|=bit(v);h.M+=w[v];h.B+=4*w[v]-1;
            }
            h.cap=(h.M==5?15:h.M<=10?31:63)-h.B;
            assert(0<=h.cap&&h.cap<=12);
            universal|=U(h.cap)<<(4*j);
            for(int a=0;a<l;++a){
                int x=h.p[a],y=h.p[(a+1)%l];
                nbr[x]|=bit(y);nbr[y]|=bit(x);
            }
            if(j<u)used|=h.mask;
        }
        for(int v=0;v<n;++v){
            deg[v]=__builtin_popcountll(nbr[v]);
            assert(deg[v]==2||deg[v]==3);
            if(deg[v]==2)deg2|=bit(v);
            for(U z=nbr[v];z;z&=z-1){
                int p=first(z);if(p<=v)continue;
                bool lower=false;
                for(int j=0;j<u;++j)
                    if((c[j].mask&bit(p))&&(c[j].mask&bit(v)))lower=true;
                if(!lower){anchors.emplace_back(v,p);anchors.emplace_back(p,v);}
            }
        }
    }
    
    U blocked[2];
    void masks(){
        for(int side=0;side<2;++side){
            // All sites of an opposite common prefix (after the marked edge).
            U f=bit(side?A:B),z=f;
            int reach=max(0,min(3,(ceiling+partner-34-max(1,wa))/2));
            for(int i=0;i<(side?0:reach);++i){
                U x=0;
                for(U y=f;y;y&=y-1)x|=nbr[first(y)];
                f=x&~core&~z;z|=f;
            }
            if(!side&&reach>0)z&=~(f&~used&~deg2);
            for(int j=0;j<u;++j)if(c[j].mask&z)z|=c[j].mask;
            blocked[side]=z;
        }
    }
    int alt(int j,U bits,int side){
        // A further passage by toggling one short cycle. Omit the endpoint tile.
        auto &g=c[j];
        int v=side?B:A;
        U mask=bit(v);
        int total=4*w[v]-1;
        vector<int> p{v};
        while(!(bits&bit(v))){
            int h=-1;
            for(U b=nbr[v]&g.mask&~mask;b;b&=b-1){
                int t=first(b);if((bit(t)&core))continue;
                if(side?g.L[t]+w[t]==g.L[v]:g.L[t]==g.L[v]+w[v]){
                    assert(h==-1);h=t;
                }
            }
            assert(h!=-1);v=h;p.push_back(v);mask|=bit(v);
            if(!(bits&bit(v)))total+=4*w[v]-1;
        }
        int val=-1000;
        for(int h=0;h<k;++h){
            auto &t=c[h];
            if(t.L[0]!=-2)continue;
            U inter=t.mask&mask;
            if(__builtin_popcountll(inter)<2)continue;
            int a=0,b=p.size()-1;
            while(!(inter&bit(p[a])))++a;
            while(!(inter&bit(p[b])))--b;
            if(__builtin_popcountll(inter)!=b-a+1)continue;
            bool valid=true;
            U z=mask|t.mask;
            for(int x=a+1;x<b;++x)z^=bit(p[x]);
            for(int x=a;x<b;++x){
                int y=find(t.p.begin(),t.p.end(),p[x])-t.p.begin();
                int s=t.p.size();
                if(t.p[(y+1)%s]!=p[x+1]&&t.p[(y+s-1)%s]!=p[x+1]){valid=false;break;}
            }
            if(!valid||(z&blocked[side]))continue;
            int score=0;
            for(U q=z&~bits;q;q&=q-1)score+=4*w[first(q)]-1;
            val=max(val,score);
        }
        return max(val,total);
    }

    void add(U bits,int ty,int fee,int M,int s,int lo,bool exit,Regional*R=nullptr){
        if((bits&core)==core)return;
        Item t{bits};t.type=ty;t.fee=fee;t.m=M;t.b=3*M+s;t.lo=lo;t.region=R;
        int distance=INF,minmass=INF;
        for(int j=0;j<k;++j){
            auto &h=c[j];U e=h.mask&bits;
            if(!e)continue;
            int need=s;
            if(ty==15&&e!=bits){
                assert(__builtin_popcountll(e)==2);
                need=9;
            }else assert(e==bits);
            if(h.cap<need)return;
            t.use|=U(need)<<(4*j);
            if(h.L[0]==-2){if(j>=u)t.cut=true;continue;}
            int l=INF,d=0;
            for(U z=e;z;z&=z-1){
                int v=first(z);l=min(l,h.L[v]);d+=w[v];
            }
            int r=h.M-d-l;
            assert(l>=0&&r>=0);
            int pd=2*min(l,r)+1+(ty==7||ty==8||ty==27||ty==28);
            minmass=min(minmass,h.M);
            if(bits&core||l>r)distance=min(distance,pd);
            if(exit){
                int plus=(bits&core)?0:alt(j,bits,0)+alt(j,bits,1);
                t.occ.push_back({j,l,r,h.B-3*d,plus});
            }
        }
        if(exit)assert(t.occ.size());
        if(!(bits&used)&&(!R||(M==2&&s==9)||(M==3&&s==3))){
            int maxother=ty==7||ty==8||ty==27||ty==28?20:21;
            maxother=min(maxother,partner);
            if((bits&bit(A))&&wa&&wa!=1+(ty==7||ty==8||ty==27||ty==28))return;
            if((bits&bit(B))&&wb&&wb!=1+(ty==7||ty==8||ty==27||ty==28))return;
            int span=wa&&wb?(bits&core?wa+wb:wa+distance):1+distance;
            if(wa==2||wb==2)maxother=min(maxother,20);
            t.shared=(span<=8&&33+span<=minmass+maxother);
            if(bits&core){
                if(!t.shared)return;
                if(!(bits&used)&&(bits&bit(A))&&deg[A]==3&&__builtin_popcountll(bits)==1)return;
                if(deg[first(bits)]==3&&__builtin_popcountll(bits)==1){
                    int v=first(bits),other=v==A?B:A;
                    int m=minmass;
                    for(int j=0;j<k;++j)if(c[j].L[0]!=-2)m=max(m,c[j].M);
                    if(m+maxother<33+max(wa,w[other])+2*w[v]+1)return;
                }
                t.force=true;
            }
        }else if((bits&core)&&!(bits&used))return;
        int v=0;
        while(!(bits&bit(order[v])))++v;
        t.cut=t.cut&&exit&&!(bits&used)&&!t.shared;
        if(t.cut){
            int j=v;
            while(j<n&&(bits&bit(order[j])))++j;
            if(j-v!=M)t.cut=false;
            if(j<n&&(nbr[order[j-1]]&bit(order[j])))t.cont=order[j];
        }
        options[order[v]].push_back(items.size());
        items.push_back(t);
    }
    void path(U z,int x,int start,int len){
        if(len>1&&start<x){
            if(len==2){
                add(z,7,DOUBLE+PLUS,2,1,8,true);add(z,8,DOUBLE,2,2,8,true);
                if(!(z&used))add(z,12,-552,2,9,12,true);
            }
            if(!(z&used)){
                if(len==3)add(z,15,-552,3,6,8,true);
                for(int s=0;s<=12;++s){
                    auto it=regs.find({len,s});
                    if(it!=regs.end())add(z,100+s,0,len,s,0,true,&it->second);
                }
            }
        }
        if(len<11)for(U n=nbr[x]&deg2&~z;n;n&=n-1){
            int v=first(n);
            if(bool(used&bit(start))==bool(used&bit(v)))path(z|bit(v),v,start,len+1);
        }
    }
    void dfs(int x,U &seen){
        order.push_back(x);seen|=bit(x);
        for(U t=nbr[x];t;t&=t-1)if(!(seen&bit(first(t))))dfs(first(t),seen);
    }
    void init(int a,int b){
        A=a;B=b;core=bit(a)|bit(b);
        items.clear();order.clear();
        U mark=0;dfs(a,mark);assert(int(order.size())==n);
        root=100;ceiling=0;adj=-LOSS*(r+u)+957;
        for(int j=0;j<k;++j){
            auto &h=c[j];fill(h.L,h.L+MAX,-1);
            auto it=find(h.p.begin(),h.p.end(),a);
            int at=it-h.p.begin(),m=h.p.size();
            int dir=h.p[(at+1)%m]==b?-1:1;
            if(it==h.p.end()||h.p[(at+m-dir)%m]!=b){
                h.L[0]=-2;continue;
            }
            root=min(root,h.M);ceiling=max(ceiling,h.M);
            int l=0;
            for(int t=0;t<m;++t){
                int v=h.p[(at+dir*t+m)%m];h.L[v]=l;l+=w[v];
            }
        }
        for(int j=0;j<u;++j){
            if(c[j].M==5)adj-=PENTA;
            if((c[j].mask&core)&&c[j].M!=5){adj=INF;return;}
        }
        masks();for(int v=0;v<n;++v)options[v].clear();
        for(int v=0;v<n;++v){
            if(w[v]==2){
                add(bit(v),27,DOUBLE+PLUS,2,0,0,false);
                add(bit(v),28,DOUBLE,2,1,0,false);
            }else{
                add(bit(v),3,UNIT,1,0,4,deg[v]==2);
                if(deg[v]==2)path(bit(v),v,v,1);
                else if(!(used&bit(v))){
                    U p=nbr[v]&deg2&~used;
                    for(U x=p;x;x&=x-1)for(U y=x&(x-1);y;y&=y-1)
                        add(bit(v)|bit(first(x))|bit(first(y)),15,-552,3,6,8,false);
                }
            }
        }
        prices.resize(items.size());active.resize(items.size());inactive.resize(items.size());
    }
    int bound=-1;
    int solve(U left,U room,int run=0){
        assert(run<64);
        if(!left)return fits(room,high-low)?0:INF;
        Key key{left|(U(run)<<58),room};
        auto it=mem.find(key);if(it!=mem.end())return it->second.first;
        int v=0;while(!(left&bit(order[v])))++v;
        int best=INF,pick=-1;
        for(int i:options[order[v]]){
            auto &t=items[i];
            if((left&t.bits)!=t.bits||!fits(t.use,room))continue;
            for(int mode=0;mode<=(bound>=0&&t.cut);++mode){
                if(mode&&run+t.m>bound)continue;
                int c=mode?inactive[i]:bound>=0&&t.cut?active[i]:prices[i];
                U after=left^t.bits;
                int nx=mode&&t.cont>=0&&(after&bit(t.cont))?run+t.m:0;
                int val=solve(after,room-t.use,nx);
                if(val!=INF&&val+c<best)best=val+c,pick=2*i+mode;
            }
        }
        mem[key]={best,pick};
        return best;
    }
    int calls=0;
    int test(U cap,U floor,int target,bool debug){
        high=cap;low=floor;
        ++calls;
        for(int j=0;j<items.size();++j)prices[j]=items[j].price(low);
        bound=-1;mem.clear();
        U left=bit(n)-1,u=high;
        int val=solve(left,u);
        if(val==INF)return val;
        val+=adj;
        if(val>=target)return val;
        for(int z=0;z<items.size();++z)if(items[z].cut){
            active[z]=items[z].price(low,1);
            inactive[z]=items[z].price(low,2);
        }
        int orig=val;val=INF;
        for(bound=0;orig+184*bound<target;++bound){
            mem.clear();
            val=solve(left,u)+adj+184*bound;
            if(val<target)break;
        }
        if(val>=target)return target;
        vector<int> sel,selected;int run=0;
        while(left){
            int a=mem.at({left|(U(run)<<58),u}).second,j=a/2;sel.push_back(j);
            Item &t=items[j];
            int mode=a%2?2:t.cut?1:0;
            prices[j]=t.price(low,mode);selected.push_back(mode);
            run=mode==2&&t.cont>=0&&((left^t.bits)&bit(t.cont))?run+t.m:0;
            left^=items[j].bits;u-=items[j].use;
        }
        U cost=high-u;
        assert(fits(low,cost));
        int improve=0,pivot=-1;
        for(int j=0;j<k;++j){
            int delta=((cost-low)>>(4*j))&15;if(!delta)continue;
            int p=0;
            for(int i=0;i<sel.size();++i){
                int h=sel[i];p+=items[h].price(low+(U(delta)<<(4*j)),selected[i])-prices[h];
            }
            if(p>improve)improve=p,pivot=j;
        }
        if(pivot==-1){
            if(debug){
                cout<<"FAILED "<<i<<" "<<A<<" "<<B<<" margin "<<val<<" adj "<<adj<<" h "<<bound<<endl;
                for(int z:sel){
                    auto &t=items[z];cout<<t.type<<" "<<prices[z]<<" "<<t.shared;
                    for(U b=t.bits;b;b&=b-1)cout<<" "<<first(b);cout<<endl;
                }
            }
            return val;
        }
        int d=4*pivot;
        int a=(low>>d)&15,b=(high>>d)&15,m=(a+int(cost>>d&15)+1)/2;
        assert(a<m&&m<=b);
        int v1=test(cap-(U(b+1-m)<<d),floor,target,debug);
        if(v1<target)return v1;
        int v2=test(cap,floor+(U(m-a)<<d),target,debug);
        return min(v1,v2);
    }
};

int main(int argc,char**argv){
    assert(argc==2);
    int n;cin>>n;assert(n==1066);
    for(int i=0;i<n;++i){
        Tile t;t.read();auto &r=regs[{t.m,t.s}];r.m=t.m;r.s=t.s;r.data.push_back(t);
    }
    ifstream in(argv[1]);in>>n;assert(n==393);
    int edges[6]{},weak[6]{},narrow[6]{},all[6]{},calls[6]{},trials[6]{};
    for(int j=0;j<n;++j){
        Frame f{};f.read(in);

        int r=f.r;
        ++all[r];
        for(auto [a,b]:f.anchors){
            ++edges[r];f.wa=f.wb=0;f.partner=21;
            f.init(a,b);if(f.adj==INF)continue;
            int baseline=f.ceiling>=20?1000:496;
            int z=f.test(f.universal,0,baseline,false);
            if(z>=baseline)continue;
            ++weak[r];
            for(int N:{17,18,19,21}){
                f.wa=f.wb=0;f.partner=N;
                int wide=f.ceiling>=20&&N<=18?1000:N==17?496:N==18?370:N==19?84:f.ceiling>=19?1:-999;
                f.init(a,b);
                if(f.test(f.universal,0,wide,false)>=wide)continue;
                ++narrow[r];
                for(int wa=1;wa<=2;wa++)for(int wb=1;wb<=2;wb++){
                    if((f.used&bit(a))&&wa==2)continue;
                    if((f.used&bit(b))&&wb==2)continue;
                    ++trials[r];
                    f.wa=wa;f.wb=wb;
                    f.init(a,b);
                    int target=N==18&&f.ceiling<20&&wa+wb<4?230:wide;
                    int ans=f.test(f.universal,0,target,false);
                    if(ans<target)f.test(f.universal,0,target,true);
                    if(ans<target)cout<<"Failed "<<f.i<<" "<<a<<" "<<b<<" "<<N<<" "<<wa<<" "<<wb<<" "<<ans<<" need "<<target<<endl;
                    assert(ans>=target);
                }
            }
        }
        calls[r]+=f.calls;
    }
    for(int r=2;r<=5;++r)
        cout<<"rank "<<r<<" frames "<<all[r]<<" anchors "<<edges[r]<<" refined "<<weak[r]<<" endpoints "<<narrow[r]<<" refined trials "<<trials[r]<<" boxes "<<calls[r]<<endl;
}

