"""A positive external-edge test of PAIRRINGS."""
import networkx as nx
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from candidates import allroutes

g=nx.Graph([(0,1)])
A=list(range(2,17));B=list(range(17,33))
for arm in [A,B]:
    nx.add_path(g,[0,*arm,1])
p,q=A[3],A[5]
nx.add_path(g,[p,33,34,q])
nx.set_node_attributes(g,1,'w')
cycles=sorted(map(len,nx.simple_cycles(g)))
assert cycles==[5,17,18,18,33,34]
sites,demand=allroutes(g)
g.remove_edge(0,1)

def price(arm):
    h=g.subgraph([0,1,*arm])
    d={}
    for i in set(sites)&set(arm):
        a,b=([len(p) for p in nx.all_simple_paths(h,i,v)] for v in (0,1))
        def potential(a,b):
            return max(4*min(a)-1.5*(max(a)+max(b))-2,
                       min(4*min(a),2*(min(a)+min(b))-2)-3*max(b))
        d[i]=max(-7,min(potential(a,b),potential(b,a)))
    return d


t=price(A+[33,34])|price(B)
assert len(t)==len(sites)
assert all(t[a]+t[b]>=p for (a,b),p in demand.items())
print("masses",cycles,"verified unordered pairs",len(demand)//2)
for order in (1,-1):
    lines=Path(f'pair_ring{order}.log').read_text().splitlines()
    pairs={(int(i),int(j)):int(v) for i,j,n,v,*tail in map(str.split,lines[:-1]) if int(n)>0}
    assert len(pairs)==24
    gap,i,j=min((v+pairs[j,i],i,j) for (i,j),v in pairs.items())
    assert gap==258
    print("order",order,"margin",gap,"at",i,j)
