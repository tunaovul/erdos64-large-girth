/* Feasible simultaneous signed assignments on every two-three ten-cycle.
   Compile with C++17 and assertions enabled. */
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>

using std::array;
using std::vector;
constexpr int N=10;
using Row=array<int,N>;
struct Entry {
    int tests=0, lowest=100000, usedSplit=0, usedSecond=0;
};
int required[7][N][N];
Row row,act,high,miss;

// Return twice the signed saving, with the desired parity at incidences.
// mode 0 and 1 break ties in opposite directions. Additional modes vary
// the cyclic order, without changing the inequalities being checked.
int saving(const vector<int>& exits,int J,int parity,int initial2,int mode) {
    Row cost{};
    int order[N], n=0;
    for (int i:exits) {
        int mx=-1000;
        for (int j:exits) if(i!=j) mx=std::max(mx,required[J][i][j]);
        cost[i]=mx;
        if((mx-parity)%2!=0) ++cost[i];
        order[n++]=i;
    }
    if(mode<=1) {
        std::sort(order,order+n,[&](int i,int j){
            if(cost[i]!=cost[j])return cost[i]>cost[j];
            return mode==0?i<j:i>j;
        });
    } else if(mode==2) std::reverse(order,order+n);
    else std::rotate(order,order+(mode-3)%n,order+n);
    int sum=2*J;
    for(int k=0;k<n;k++){
        int i=order[k];
        int best=-1000;
        for(int j:exits) if(j!=i)
            best=std::max(best,2*required[J][i][j]-cost[j]);
        cost[i]=best;
        assert((best-parity)%2==0);
        sum+=best;
    }
    for(int i:exits)for(int j:exits)if(i<j)
        assert(cost[i]+cost[j]>=2*required[J][i][j]);
    return initial2+n-2-sum;
}

void demands(int t,int eight,int soft){
    for(int i=0;i<N;i++){
        row[i]=i==0||i==t?3:i==eight?8:7;
        act[i]=row[i]==3?2:(soft>>i&1)?3:4;
        high[i]=row[i]==3?2:row[i]==7&&act[i]==4?3:4;
        miss[i]=row[i]==3?0:row[i]==7?(act[i]==3):(act[i]==4);
    }
    for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
        int lower[2]={0},upper[2]={0};
        for(int v=0;v<N;v++)if(v!=i&&v!=j){
            int side=(i<v&&v<j);
            lower[side]+=act[v];
            upper[side]+=row[v];
        }
        int bound=high[i]+high[j]+std::min(lower[0],lower[1]);
        int both=2*(high[i]+high[j])-miss[i]-miss[j]+lower[0]+lower[1];
        int w=2*std::min(bound,both/2)-row[i]-row[j]-std::max(upper[0],upper[1]);
        for(int J=0;J<=6;J++){
            int z=w;
            if(i<5&&j>=5)z+=(j==i+5&&i<=t)?-J:std::max(0,J-3);
            required[J][i][j]=required[J][j][i]=z;
        }
    }
}

int longest_run(int mask,bool backwards){
    int run=0, top=0;
    for(int k=0;k<2*N;k++){
        int i=backwards?(2*N-1-k)%N:k%N;
        run=(mask>>i&1)?0:run+act[i];
        top=std::max(top,run);
    }
    return top;
}

void check(bool backwards){
    array<Entry,11> stat{};
    int tests=0;
    for(int z=1;z<=5;z++){
        int t=backwards?6-z:z;
        for(int a=-1;a<N;a++){
            int eight=backwards?8-a:a;
            if(eight==0||eight==t)continue;
            for(int s=0;s<1024;s++){
                int soft=backwards?1023-s:s;
                if((soft&(1|(1<<t))) || __builtin_popcount(soft)>3)continue;
                demands(t,eight,soft);
                for(int m=1;m<1024;m++){
                    int mask=backwards?1024-m:m;
                    int g=__builtin_popcount(mask);
                    if(g<2)continue;
                    vector<int> exits;
                    int first2=0,second2=0;
                    int paid=92*longest_run(mask,backwards);
                    for(int i=0;i<N;i++){
                        bool exit=mask>>i&1;
                        if(exit)exits.push_back(i);
                        int score=exit?(row[i]==3?1:-1):2*act[i]-row[i];
                        first2+=2*score;
                        second2+=2*score+(exit?(row[i]==8?-1:1):0);
                        paid+=exit?6:row[i]==3?401:(row[i]==8?122:6)+464*(act[i]==3);
                    }
                    int primary=0, other=0, chosen=0;
                    for(int J:{0,6,5,4,3,2,1}){
                        int v=saving(exits,J,1,first2,int(backwards));
                        if(v>primary){primary=v;chosen=J;}
                        if(paid+81*primary>=1472)break;
                    }
                    if(paid+81*primary<1472){
                        for(int J=0;J<=6;J++)for(int mode=0;mode<9;mode++){
                            int v=saving(exits,J,1,first2,mode);
                            if(v>primary){primary=v;chosen=J;}
                            if(g>=4)other=std::max(other,saving(exits,J,0,second2,mode));
                        }
                    }
                    int got=paid+81*primary+12*other;
                    assert(got>=1472);
                    ++tests;
                    ++stat[g].tests;
                    stat[g].lowest=std::min(stat[g].lowest,got);
                    stat[g].usedSplit+=chosen>0;
                    stat[g].usedSecond+=other>0;
                }
            }
        }
    }
    assert(tests==4239405);
    std::cout<<"backward "<<backwards<<" tests "<<tests<<"\n";
    std::cout<<"exits tests minimum split-in-S positive-S_int\n";
    for(int g=2;g<=10;g++)
        std::cout<<g<<" "<<stat[g].tests<<" "<<stat[g].lowest<<" "
                 <<stat[g].usedSplit<<" "<<stat[g].usedSecond<<"\n";
}
int main(){check(false);check(true);}
