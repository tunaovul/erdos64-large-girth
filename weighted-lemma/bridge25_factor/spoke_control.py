"""Combine the exterior margins and test actual passages on two central regions."""
from pathlib import Path
import networkx as nx
from itertools import combinations

def lines(file):
    return [tuple(map(int,x.split())) for x in Path(file).read_text().splitlines()]

def combine(order):
    tests=lines(f'spokes{order}.txt')
    assert len(tests)==len(set(tests))==330
    queries=lines(f'spoke_query{order}.txt')
    assert len(queries)==len(set(queries))==130
    results=lines(f'spoke_ring{order}.log')
    ring={(a,m,s,d):v for a,m,s,d,v,n in results}
    want={(a,m,s,d) for m,s,d in queries for a in range(17-m,1+(63-s)//3-m)}
    assert set(ring)==want and len(ring)==len(results)
    noncircle=Path(f'spoke_any{order}.log').read_text().splitlines()
    expected = [(2,141,3025,357,1036,3053), (3,143,3307,121,1304,3307),
                (4,102,2707,0,1235,2707), (5,7,126,0,100,126)]
    assert noncircle == [
        f"rank {r} frames {f} trials {n} marked {k} lower target {w} boxes {t}"
        for r,f,n,k,w,t in expected]
    # Check the predicate in the certificate that is rebuilt for each replay.
    code = Path("spoke_any.cpp").read_text()
    assert code.count("int req=!marked&&m>=5&&s<6&&f.root<=12?-712:339;")==1
    assert len(results)==308 and sum(z[-1] for z in results)==2330999
    def price(a,m,s,d):
        high=-712 if m>=5 and s<6 and a<=12 else 339
        return [ring[a,m,s,d],high]
    checks=[[],[],[]]
    for M,j,m,s,u,t,fee,d,cross in tests:
        for a in range(17-m,1+(63-s)//3-m):
            for b in range(17-u,1+(63-t)//3-u):
                if a+b+cross<33:continue
                for i,x in enumerate(price(a,m,s,d)):
                    for k,y in enumerate(price(b,u,t,d)):
                        checks[i+k].append(x+y+fee)
    print("order",order,"words",sum(z[-1] for z in results),"tests",[len(x) for x in checks],"minima",[min(x) for x in checks])
    assert [len(x) for x in checks]==[393,786,393]
    assert [min(x) for x in checks]==[468,302,1]
    return sorted(tests),sorted(results)

def exercise(k,p,q,n,m):
    R=nx.cycle_graph(k)
    G=R.copy()
    tags={}
    def paths(a,b):
        return list(map(len,nx.all_simple_paths(R,a,b)))
    values=[paths(a,b) for a in p for b in q]
    B=[3*max(x) for x in values]
    K=8*max(map(min,values))-max(B[0]+B[3],B[1]+B[2])
    toll=max(-12,-((-K)//2))
    for (x,y),l in ((p,n),(q,m)):
        i=len(G)
        nx.add_path(G,[x,*range(i,i+l),y])
        for j in range(l):tags[i+j]=max(-11,4*min(j+1,l-j)-1.5*(l+1)+toll/2)
    for v in R:
        if G.degree(v)==2:tags[v]=-5
    L=sorted(map(len,nx.simple_cycles(G)))
    assert all((t:=1<<(h.bit_length()-1))<h and 3*h<4*t for h in L)
    assert len(tags)==sum(G.degree(z)==2 for z in G)
    count=0
    for a,b in combinations(tags,2):
        V=sorted(map(len,nx.all_simple_paths(G,a,b)))
        assert tags[a]+tags[b]>=4*V[0]-3*V[-1]
        assert all(3*(y-x)<=63 for x,y in zip(V,V[1:]))
        count+=1
    print("region",k,"cycle masses",L,"unordered pairs",count)

if __name__=="__main__":
    assert combine(1)==combine(-1)
    exercise(9,(0,3),(5,1),13,15)
    exercise(5,(0,2),(1,3),14,15)
