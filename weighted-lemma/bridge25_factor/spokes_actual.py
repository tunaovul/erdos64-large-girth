import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixed_tiles import *
from collections import Counter,defaultdict
def stems(order):
    tools=run_path("../bridge25_series/double/fast.py")
    for m,s,g,x,y in list(decorated(tools["allG"]))[::order]:
        w=nx.get_node_attributes(g,'w')
        M=sum(w.values())
        if M not in (5,9,10,11):continue
        sites=[v for v in g if g.degree(v)==2]
        @lru_cache(None)
        def sig(x,y):
            p=list(nx.all_simple_paths(g,x,y))
            bm=lambda p:sum(w[v] for v in p)
            return min(map(bm,p)),max(4*bm(z)-len(z) for z in p)
        rank=g.size()+1-len(g)
        j=sum(v-1 for v in w.values())
        fee=(M-2*j)*656+j*122+70*(max(0,3*M+2*j-31) if rank==1 else 0)-2100*rank
        for a,b in combinations([z for z in sites if z not in (x,y)],2):
            u,v=sig(a,b)
            t=v-3*u
            if t>12:continue
            C=[sig(i,k) for i in (x,y) for k in (a,b)]
            G=max(C[0][1]+C[3][1],C[1][1]+C[2][1])
            K=8*max(a for a,b in C)-G
            yield M,j,m,s,u,t,fee,K,C,g,(x,y),(a,b)

def main(order):
    assert order in (1,-1)
    data=set()
    limit=0
    total=0
    for M,j,m,s,u,t,fee,K,C,g,(x,y),(a,b) in stems(order):
        w=nx.get_node_attributes(g,'w')
        def ways(l,r):
            for P in nx.all_simple_paths(g,x,l):
                for Q in nx.all_simple_paths(g,y,r):
                    if not set(P)&set(Q):yield sum(w[v] for v in P+Q)
        cross=min((*ways(a,b),*ways(b,a)))
        for i,k in combinations([v for v in g if g.degree(v)==2],2):
            d=min(sum(w[v] for v in p) for p in nx.all_simple_paths(g,i,k))
            limit=max(limit,d)
        toll=max(-12,-((-K)//2))
        for l,v in ((m,s),(u,t)):
            assert 2<=l<=6
            assert v>=[0,0,9,3,9,3,0][l]
            assert toll<=[0,0,-1,-1,-1,-4,-6][l]
        data.add((M,j,m,s,u,t,fee,toll,cross))
        data.add((M,j,u,t,m,s,fee,toll,cross))
        total+=1
    assert limit==6
    tests={(m,s,d) for M,j,m,s,u,t,f,d,c in data}
    print("actual terminal choices",total,"summaries",len(data),"word tests",len(tests),"diameter",limit)
    with open(f"spokes{order}.txt","w") as o:
        for z in sorted(data)[::order]:print(*z,file=o)
    with open(f"spoke_query{order}.txt","w") as o:
        for z in sorted(tests)[::order]:print(*z,file=o)


if __name__=="__main__":
    main(int(sys.argv[1]))

