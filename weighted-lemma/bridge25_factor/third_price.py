"""Per-class prices for a signed contraction when every exterior y is at most -7."""
from pathlib import Path
from itertools import combinations,product
from functools import lru_cache
from collections import Counter,defaultdict
from ast import literal_eval
import sys
import networkx as nx

scale=int(sys.argv[1])
assert 0<=scale<=495 and scale%15==0
order=int(sys.argv[2])
assert order in (-1,1)
K=314+scale
Q=1472+2*K
unit=656+4*scale//5
pair=122+7*scale//15
seven=70+scale//15
mu=1000-2*scale


def runs(points):
    # Least of mu times number of exits plus 184 times longest port run.
    best=10**7
    for cap in range(sum(w for w,id in points)+1):
        prev=None
        a=0
        for w,z in points:
            if z!=prev:
                f=[a]*(cap+1)
                prev=z
            f=[min(a+mu,f[j-w] if j>=w else 10**6) for j in range(cap+1)]
            a=f[-1]
        best=min(best,a+184*cap)
    return best


def regions(order):
    f=open(f"mixed_tiles{order}.txt")
    data={}
    for i in range(int(next(f))):
        m,s,r,fee,n,cap=map(int,next(f).split())
        sites=[tuple(map(int,next(f).split()[:2])) for j in range(n)]
        for j in range(n*(n-1)//2):next(f)
        d=(306*2*r-fee)//462+sum(w==2 for w,id in sites)
        u=n+2*r-d
        assert cap==u*12+d*7
        # b=3M+d+eights. eights at most 31-3M-d.
        add=max(0,2*d+3*(u+2*d)-31) if r==1 else 0
        price=unit*u+pair*d+add*seven-Q*r+(0 if m<=3 else runs(sites))
        data[m,s]=min(data.get((m,s),10**6),price)
    out=defaultdict(list)
    for (m,s),c in sorted(data.items()):
        if not out[m] or out[m][-1][1]>c:out[m].append((s,c))
    return out


two=regions(order)
def mask(S):
    return sum(1<<v for v in S)


def solve(G,W,r):
    def size(p):return len(p)+len(set(p)&W)
    g=[0,21,30,38,45,51][r]-size(G)
    Cs=[set(c) for c in nx.simple_cycles(G) if size(c)<=21]
    cap=tuple(63-3*size(c)-len(c&W) for c in Cs)
    assert min(cap)>=0 and g>=0
    def paths(p):
        if len(p)>1 and p[0]<p[-1]:yield p
        if size(p)<11:
            for x in G[p[-1]]:
                if x not in p:yield from paths(p+(x,))
    def pieces():
        for x,y in G.edges():
            if G.degree(x)==G.degree(y)==2:
                price=tuple(int(x in c) for c in Cs)
                both=tuple(2*b for b in price)
                yield (x,y),0,price,pair+seven,'dbl'
                yield (x,y),0,both,pair,'dbl'
                yield (x,y),0,tuple(9*b for b in price),-552,'fif'
        for v in G:
            if v in W:continue
            for x,y in combinations(G[v],2):
                if G.degree(x)==G.degree(y)==2:
                    price=tuple(0 if v not in c else 6 if {x,y}<=c else 9 for c in Cs)
                    yield (x,v,y),0,price,-552,'fif'
        for x in G:
            if G.degree(x)==3:continue
            for p in paths((x,)):
                if G.degree(p[-1])==3:continue
                m=size(p)
                A=[0]+[i for i,v in enumerate(p) if G.degree(v)==3]+[len(p)-1]
                if len(A)==2:
                    for s,c in two[m]:
                        price=tuple(s*int(x in C) for C in Cs)
                        yield p,0,price,c,'pent' if m<=3 else 'tile'
                    continue
                for k in (5,9,10):
                    if m>k or (k>5 and len(A)!=3):continue
                    for e0,e1 in product((1,2),repeat=2):
                        if e0>A[1] or e1>len(p)-1-A[-2]:continue
                        B=[e0]+[1+int(p[j] in W) for j in A[1:-1]]+[e1]
                        if k==5 and max(B)>1:continue
                        if k==9 and len(set(B))>1:continue
                        if k==10 and sum(B)>4:continue
                        P=[set(p[:e0])]+[{p[j]} for j in A[1:-1]]+[set(p[-e1:])]
                        def span(i,j):
                            h=min(z for z,v in enumerate(p) if v in P[i])
                            l=max(z for z,v in enumerate(p) if v in P[j])
                            return size(p[h:l+1])
                        gaps=[span(i,i+1)-B[i]-B[i+1] for i in range(len(A)-1)]
                        omitted=k-m
                        if max(gaps)>omitted:continue
                        gain=omitted-min(gaps)
                        if gain>g:continue
                        if any(min(span(i,j),k+B[i]+B[j]-span(i,j))<(2 if k==5 else 4) for i,j in combinations(range(len(B)),2)):continue
                        price=[]
                        for c in Cs:
                            I=set(p)&c
                            if not I:price.append(0);continue
                            idx=[i for i,h in enumerate(P) if I&h]
                            if len(idx)<2:break
                            i,j=min(idx),max(idx)
                            d=span(i,j)
                            if size(I)!=d or not P[i]<=I or not P[j]<=I:break
                            diff=k+B[i]+B[j]-2*d
                            if size(c)+diff<17:break
                            terminal=sum(t==2 for t in (B[i],B[j]))
                            price.append(max(terminal,3*diff+terminal)-len(I&W))
                        else:
                            ds=sum(w==2 for w in B)
                            opts=[]
                            step=15 if k==5 else 31
                            for d in range(ds,step-3*k+1):
                                if 2*(d-ds)>sum(gaps)+omitted:continue
                                if d-ds>sum(v//2 for v in gaps+[omitted]):continue
                                h=k-2*d
                                addon=max(0,2*d+3*k-step)
                                credit=184 if k>5 and h+d>len(A) and mu>=184 else 0
                                opts.append(unit*h+pair*d+addon*seven+credit-Q)
                            if opts:yield p,gain,tuple(max(0,x) for x in price),min(opts),'pent' if k==5 else 'branch'
    V=list(nx.dfs_preorder_nodes(G,list(G)[::order][0]))
    full=mask(G)
    D=dict(nx.all_pairs_dijkstra_path_length(G,cutoff=4,weight=lambda x,y,d:1+0.5*((x in W)+(y in W))))
    mint=lambda a,b:min(size(c) for c in Cs if a in c and b in c)
    marks={x:mask(y for y,d in t.items() if mint(x,y)>=17+max(1,int(d))) for x,t in D.items()}
    used=defaultdict(set)
    choices={(0,0,(0,)*len(cap),0,0,0)}
    maximum=max(map(size,Cs))
    for x in G:
        if x in W and max(size(c) for c in Cs if x in c)<19:continue
        choices.add((0,0,(0,)*len(cap),marks[x],0,0))
        if G.degree(x)==2:
            a=marks[x]&~mask([x,*G[x]])
            choices.add((1<<x,0,(0,)*len(cap),a,unit,1))
    for p,gain,price,cost,kind in pieces():
        if gain>g or any(b>a for a,b in zip(cap,price)):continue
        m=mask(p)
        public=kind in ('dbl','pent')
        used[min(p,key=V.index)].add((m,gain,price,cost,public))
        if public:
            lose=0
            for x in p:lose|=marks[x]
            choices.add((m,gain,price,lose,0 if kind=='pent' or lose&m else cost,0))
            if kind=='dbl':
                for x in p:lose&=~mask([x,*G[x]])
                choices.add((m,gain,price,lose,cost,1))
    used={x:sorted(used[x])[::order] for x in G}
    @lru_cache(None)
    def dfs(m,g,u,loss):
        if not m:return 0
        x=next(t for t in V if m>>t&1)
        h=m^(1<<x)
        best=dfs(h,g,u,loss&h)
        if not ((1<<x)&loss):best+=pair if x in W else unit
        for y,d,a,t,public in used[x]:
            if y&m!=y or d>g:continue
            c=0 if public and y&loss else t
            if any(v>w for v,w in zip(a,u)):continue
            h=m^y
            best=min(best,c+dfs(h,g-d,tuple(w-v for v,w in zip(a,u)),loss&h))
        return best
    answer=[10**9,10**9]
    for f,gain,a,loss,add,winner in sorted(choices):
        answer[winner]=min(answer[winner],add+dfs(full^f,g-gain,tuple(w-v for v,w in zip(a,cap)),loss&~f))
    dfs.cache_clear()
    return maximum,*answer


if __name__=='__main__':
    print(Q,K,unit,pair,seven,mu,two,flush=True)
    totals=Counter()
    bounds=defaultdict(list)
    for i,line in enumerate(open(f"../bridge25_light/w{order}.txt")):
        r,W,E=literal_eval(line)
        if len(sys.argv)>3 and r not in list(map(int,sys.argv[3:])):continue
        maximum,val,won=solve(nx.Graph(E),set(W),r)
        margin=val-Q*r+1472
        special=won-Q*r+1472
        if scale==405:
            assert margin>=120
            if maximum>=20:assert margin>=1452
            if maximum>=19:assert special>=1452
        totals[r]+=1
        bounds[r].append((maximum,margin,special))
        print(i,r,maximum,margin,special,flush=True)
    if len(sys.argv)==3:
        assert sorted(totals.items())==[(1,5),(2,36),(3,110),(4,102),(5,7)]
        for r in sorted(totals):
            D=bounds[r]
            print("rank",r,totals[r],min(x for m,x,y in D),min(x for m,x,y in D if m>=20),min(y for m,x,y in D if m>=19))
