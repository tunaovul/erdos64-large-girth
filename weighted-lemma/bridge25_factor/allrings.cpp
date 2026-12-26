// Simultaneous signed splits on isolated circles. Use with assertions enabled.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
constexpr int N=21;
using Row=array<int,N>;
int direction=1;
// Symbols for 3, 7/8, 15 with exceptional and ordinary turn respectively.
constexpr int mass[]={0,1,2,3,2}, upper[]={0,3,7,15,15};
constexpr int cubic[]={0,168,-156,-662,-662}, port[]={0,563,122,-480,-200};
constexpr int diff[]={0,0,1,0,2};
struct End {int a,b,s,e;};
const vector<End> endpoints[]={
    {}, {{2,2,0,0}},
    {{3,3,0,0},{4,3,1,0},{4,3,0,1},{4,4,1,1}},
    {{4,4,0,0}}, {{6,4,0,0}}
};
struct Stats {
    int active=0,omitted=0,calls=0,leaves=0,bad=0,depth=0,margin=100000;
    int tests=0,all=0,uncovered=0;
    void report(int m){
        cout<<m<<" "<<active<<" "<<omitted<<" "<<calls<<" "<<leaves<<" "<<depth<<" "
            <<margin<<" "<<bad<<" "<<tests<<" "<<all<<" "<<uncovered<<"\n";
    }
};
Stats w;
struct Arc {int alo=0,ahi=0,blo=0,bhi=0;};
struct Bound {int mask,p;};
struct Group {
    int side,rank;
    vector<Bound> pair,quart;
};
struct Demo {
    int margin=-100000;
    int suggest=-1;
};
struct Circle {
    int m,n,soft,eights;
    Row r{},C{},P{};
    int pair[N][N]{};
    int lo[N][N]{},hi[N][N]{};
    Arc arc[N][N]{};
    vector<Group> groups;
    explicit Circle(const Row& word,int len,int s):m(s),n(len),r(word) {
        int b=0,h=0;
        for(int i=0;i<n;++i) {
            b+=upper[r[i]]; h+=r[i]==2; C[i]=cubic[r[i]]; P[i]=port[r[i]];
        }
        int k=m<8?4:m<16?8:16;
        soft=min(h,2*m-2*k-1);eights=min(h,4*k-b-1);
        assert(soft>=0&&eights>=0);
        for(int i=0;i<n;++i) {
            int a=0,b=0,c=0;
            for(int s=1;s<n;++s) {
                int j=(i+s)%n;
                arc[i][j]={a-min(soft,c),a,b,b+min(eights,c)};
                a+=2*mass[r[j]];b+=upper[r[j]];c+=r[j]==2;
            }
        }
        for(int i=0;i<n;++i) for(int j=0;j<i;++j) {
            auto x=arc[i][j],y=arc[j][i];
            lo[i][j]=lo[j][i]=min(x.alo,y.alo);
            hi[i][j]=hi[j][i]=max(x.bhi,y.bhi);
            int best=-1000;
            for(auto a:endpoints[r[i]]) for(auto b:endpoints[r[j]]) {
                if(a.s+b.s>soft||a.e+b.e>eights) continue;
                int u=min(a.a+b.a+min(x.ahi,y.ahi),(a.a+a.b+b.a+b.b+x.ahi+y.ahi)/2);
                int v=max(x.blo,y.blo)+upper[r[i]]+upper[r[j]]+a.e+b.e;
                best=max(best,2*u-v-1);
            }
            pair[i][j]=pair[j][i]=best;
        }
        // Search split order first among those with smallest within-group maxima.
        for(int a=0;a<n;++a)for(int b=a+1;b<n;++b){
            Group g;
            g.side=(1<<b)-(1<<a);
            int score=0;
            for(int i=0;i<n;++i)for(int j=0;j<i;++j){
                int bits=(1<<i)|(1<<j);
                if(!cross(bits,g.side))score+=max(0,pair[i][j]+5);
                g.pair.push_back({bits,pair[i][j]});
            }
            g.rank=score;
            groups.push_back(std::move(g));
        }
        stable_sort(groups.begin(),groups.end(),[](auto &a,auto &b){return (a.rank) < (b.rank);});
    }
    static bool cross(int bits,int side){return __builtin_popcount(bits&side)==1;}
    static int qmin(int W,int l,int g) {
        if(g>64)return W-3;
        int c=min({20,2*l-2,max(65-g,2*l-40)});
        return W-3-max(0,c);
    }
    int quart(int i,int j,int k,int u,const Row* y=nullptr) {
        int s=pair[i][k]+pair[j][u], t=pair[i][u]+pair[j][k], r0=pair[i][j]+pair[k][u];
        int f=arc[i][j].ahi+arc[k][u].ahi;
        int b=arc[j][k].ahi+arc[u][i].ahi;
        int F=arc[i][j].blo+arc[k][u].blo;
        int B=arc[j][k].blo+arc[u][i].blo;
        int d=diff[r[i]]+diff[r[j]]+diff[r[k]]+diff[r[u]];
        int li=lo[i][k]+lo[j][u]-min(f,b)-d;
        int gi=hi[i][k]+hi[j][u]-max(F,B);
        int ln=lo[i][u]+lo[j][k]-f-d;
        int gn=hi[i][u]+hi[j][k]-F;
        if(y){
            // Re-check directly at the exhibited offset sum.
            int z=(*y)[i]+(*y)[j]+(*y)[k]+(*y)[u];
            auto verify=[&](int v,int other,int l,int g){
                int c=v-z-3;
                if(c<=0)return;
                assert(other<=z||r0<=z-20);
                assert(c<=20&&2*l>=c+2&&g<=64);
                assert(c+g<=65||l>=20+(c+1)/2);
            };
            verify(s,t,li,gi);verify(t,s,ln,gn);
        }
        int alt=min({max(s,t)-3,min(s,t),r0+20});
        return max({qmin(s,li,gi),qmin(t,ln,gn),alt});
    }
    void build(Group&g) {
        if(g.quart.size())return;
        int a=__builtin_ctz(g.side);
        int b=a+__builtin_popcount(g.side);
        for(int i=a;i<b;++i)for(int j=i+1;j<b;++j)
        for(int k=b;k<n+a;++k)for(int z=k+1;z<n+a;++z){
            int u=k%n,v=z%n;
            int p=quart(i,j,u,v);
            if(p>-32)g.quart.push_back({(1<<i)|(1<<j)|(1<<u)|(1<<v),p});
        }
        g.quart.push_back({0,-1000});
    }
    static int sum(const Row&y,int mask){
        int z=0;
        for(;mask;mask&=mask-1)z+=y[__builtin_ctz(mask)];
        return z;
    }
    int loss(int ports)const {
        int best=0,c=0;
        for(int t=0;t<2*n;++t) {
            int i=t%n;
            c=(ports>>i&1)?c+mass[r[i]]:0;
            best=max(best,c);
        }
        return 184*best;
    }
    bool test(int fixed,int ports,int depth){
        ++w.calls;
        int bits=((1<<n)-1)^ports;
        if(__builtin_popcount(bits)<2)return true;
        int base=loss(ports)-1472-162;
        Row start{};
        for(int i=0;i<n;++i) {
            if(ports>>i&1)base+=P[i];
            else if(fixed>>i&1)start[i]=-8;
            else start[i]=(C[i]-P[i]-161)/162;
        }
        Demo best;
        auto account=[&](const Row&y,int J){
            int pay=base-162*J;
            int low=1<<30,alt=-1;
            for(int v=bits;v;v&=v-1){
                int i=__builtin_ctz(v);
                int c=C[i]-162*y[i];
                if(fixed>>i&1)pay+=c;
                else{
                    pay+=min(c,P[i]);
                    if(c-P[i]<low){low=c-P[i];alt=i;}
                }
            }
            if(pay>best.margin)best={pay,alt};
            return pay;
        };
        int cap=account(start,0)/162;
        best={};
        auto check=[&](Group&g,int J,const Row&y){
            for(auto [s,p]:g.pair)if(!(s&ports))
                assert(sum(y,s)+(cross(s,g.side)?J:0)>=p);
            for(auto [s,p]:g.quart)if(!(s&ports))assert(sum(y,s)>=p);
            for(int i=0;i<n;++i)assert(y[i]>=start[i]&&y[i]>=-8);
            int a=__builtin_ctz(g.side),b=a+__builtin_popcount(g.side);
            for(int i=a;i<b;++i)for(int j=i+1;j<b;++j)
            for(int k=b;k<n+a;++k)for(int z=k+1;z<n+a;++z){
                int u=k%n,v=z%n;
                int mask=(1<<i)|(1<<j)|(1<<u)|(1<<v);
                if(!(mask&ports))quart(i,j,u,v,&y);
            }
            int p=account(y,J);
            assert(p>=0);
            ++w.leaves;w.depth=max(w.depth,depth);w.margin=min(w.margin,p);
            w.tests+=1<<(__builtin_popcount(bits^fixed));
        };
        for(auto& g:groups){
            if(g.rank>=groups.front().rank+15&&depth<3)break;
            build(g);
            for(int J:{11,10,9,8,7,6,5,4,3,2,1,0,12,13}){
                if(J>cap)continue;
                vector<Bound> need;
                for(auto [s,p]:g.pair)if(!(s&ports)){
                    int d=p-sum(start,s)-(cross(s,g.side)?J:0);
                    if(d>0)need.push_back({s,d});
                }
                for(auto [s,p]:g.quart)if(!(s&ports)){
                    int d=p-sum(start,s);
                    if(d>0)need.push_back({s,d});
                }
                for(int mode=0;mode<2;++mode) {
                    Row y=start;
                    vector<Bound> work=need;
                    while(work.size()){
                        Row score{};
                        for(auto [s,p]:work)for(int v=s;v;v&=v-1)
                            score[__builtin_ctz(v)]+=1+(mode?p:0);
                        int i=max_element(score.begin(),score.end())-score.begin();
                        ++y[i];
                        int u=0;
                        for(auto [s,p]:work)if((p-((s>>i)&1))>0)
                            work[u++]={s,p-((s>>i)&1)};
                        work.resize(u);
                    }
                    for(int i=0;i<n;++i)if(y[i]>start[i]){
                        int delta=y[i]-start[i];
                        for(auto [s,p]:need)if((s>>i)&1)
                            delta=min(delta,sum(y,s)-sum(start,s)-p);
                        y[i]-=delta;
                    }
                    if(account(y,J)>=0){check(g,J,y);return true;}
                    if(!need.size())break;
                }
            }
        }
        if(bits==fixed||depth>=N){
            ++w.bad;
            if(w.bad<10){
                cout<<"BAD ";
                for(int i=0;i<n;++i)cout<<r[i];
                cout<<" "<<fixed<<" "<<ports<<" "<<best.margin<<"\n";
            }
            return false;
        }
        int i=best.suggest;
        if(i<0)i=__builtin_ctz(bits^fixed);
        assert(((bits^fixed)>>i)&1);
        return test(fixed|(1<<i),ports,depth+1)&&test(fixed,ports|(1<<i),depth+1);
    }
};
void generate(Row &word,int n,int left,int slack,int m){
    if(left>0){
        for(int a=1;a<=4;++a){
            int i=direction>0?a:5-a;
            int price=upper[i]-3*mass[i];
            if(mass[i]<=left&&price<=slack&&(!n||i>=word[0])){
                word[n]=i;
                generate(word,n+1,left-mass[i],slack-price,m);
            }
        }
        return;
    }
    for(int d:{-1,1})for(int j=0;j<n;++j){
        for(int i=0;i<n;++i){
            int x=word[(n+j+d*i)%n];
            if(x<word[i])return;
            if(x>word[i])break;
        }
    }
    int light=count(word.begin(),word.begin()+n,1);
    if(n==5||light<=2||(m==9&&n==6)){++w.omitted;return;}
    ++w.active;
    if(direction<0)reverse(word.begin(),word.begin()+n);
    Circle c(word,n,m);
    if(direction<0)reverse(word.begin(),word.begin()+n);
    if(c.test(0,0,0))++w.all;else ++w.uncovered;
}
int main(int argc,char **argv){
    assert(argc==2);direction=stoi(argv[1]);assert(direction==1||direction==-1);
    Row word{};
    cout<<"mass active omitted calls leaves depth margin bad tests all uncovered\n";
    for(int m:{5,9,10,17,18,19,20,21}){
        w={};
        int k=m<8?4:m<16?8:16;
        generate(word,0,m,4*k-1-3*m,m);
        w.report(m);
        assert(!w.bad&&w.all==w.active);
    }
}
