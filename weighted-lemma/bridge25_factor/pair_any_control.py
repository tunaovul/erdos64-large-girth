"""Two independent passage controls and a finite arithmetic check for PAIRANY."""
import networkx as nx
from pathlib import Path
from itertools import combinations

def theta(tag):
    g=nx.Graph()
    for a in range(3):
        nx.add_path(g,[(tag,0),*((tag,a,i) for i in range(1,9)),(tag,1)])
    return g

def exercise(marked):
    x=theta('x')
    if not marked:
        a,b=('x',0,4),('x',0,5)
        y=nx.relabel_nodes(theta('y'),{('y',0,4):a,('y',0,5):b})
    else:
        a,b=('x',0,1),('x',0)
        y=nx.Graph()
        nx.add_path(y,[a,b,('x',1,1),*range(17),a])
        nx.add_path(x,[('x',2,2),-1,-2,('x',2,4)])
    g=nx.compose(x,y)
    L=sorted(map(len,nx.simple_cycles(g)))
    assert all((k:=1<<(n.bit_length()-1))<n and 3*n<4*k for n in L)
    assert g.number_of_edges()+1-len(g)==4
    s={i for i in g if g.degree(i)==2}
    pos=set(x)&set(y)
    T={}
    for h in (x,y):
        q=h.copy()
        q.remove_edge(a,b)
        left=q.subgraph(set(q)-(pos-{a}))
        right=q.subgraph(set(q)-{a})
        for i in s&set(h):
            if i in pos:
                T[i]=-11
                continue
            l,r=4*(nx.shortest_path_length(q,i,a)+1),4*(nx.shortest_path_length(q,i,b)+1)
            S=sum(3*max(len(p) for p in nx.all_simple_paths(d,i,t)) for d,t in ((left,a),(right,b)))
            T[i]=max(-11,min(l,r,(l+r)/2-2)-S/2)
    n=0
    for i,j in combinations(s,2):
        paths=sorted(len(p) for p in nx.all_simple_paths(g,i,j))
        assert all(3*(b-a)<=63 for a,b in zip(paths,paths[1:]))
        assert T[i]+T[j]>=4*paths[0]-3*paths[-1]
        n+=1
    print("marked",marked,"masses",L,"unordered pairs",n)
    if marked:
        assert -1 in T
    if marked:assert max(T.values())>=-10

for b in (False,True):
    exercise(b)

M=(1<<64)-1
G=int('8'*16,16)
for a in range(256):
    for b in range(256):
        x=a*int('01'*8,16)
        y=b*int('01'*8,16)
        r=(y|G)-(x&~G)
        assert 0<=r<=M
        ok=not ((~y&x&G)|(~r&~(y^x)&G))
        assert ok==(a%16<=b%16 and a//16<=b//16)
print("65536 byte comparisons against the packed test")
for i in (1,-1):
    p=Path(f"pair_any{i}.log").read_text().splitlines()
    assert len(p)==4 and all("rank " in line for line in p)
    assert [int(line.split()[3]) for line in p]==[141,143,102,7]
    for m in (3,4):
        line=Path(f"ring_base_pair{m}_{i}.log").read_text().splitlines()
        assert len(line)==26 and line[-1].endswith(str(m))
        assert sum(int(x.split()[2])>0 for x in line[:-1])==24
print("both orders reached all classes and ring rows")
