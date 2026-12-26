"""Explicit legal three-class tests for THIRDROUTE and THIRDPRICE."""
import networkx as nx
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from candidates import allroutes


def link(g,a,b,d):
    p=list(range(len(g),len(g)+d-1))
    nx.add_path(g,[a,*p,b])


def nested():
    g=nx.path_graph(4)
    link(g,0,3,17)
    link(g,0,3,17)
    link(g,1,2,19)
    return g


def turns():
    g=nx.empty_graph(4)
    for i in (1,2,3):
        link(g,0,i,3)
    for i,j in combinations((1,2,3),2):
        link(g,i,j,14)
    return g


def test(name,g,saved):
    cs=list(nx.simple_cycles(g))
    m=sorted(map(len,cs))
    assert m[:3]==[20,20,20]
    assert all(33<=x<=42 for x in m[3:])
    assert g.size()-len(g)+1==3
    edges=lambda c:{tuple(sorted((c[i-1],x))) for i,x in enumerate(c)}
    w=[edges(c) for c in cs if len(c)==20]
    assert len(set.union(*w))==g.size()
    assert bool(set.intersection(*w))==(saved==2)
    nx.set_node_attributes(g,1,'w')
    opts,p=allroutes(g)
    assert max(p.values())<=-14
    print(name,"masses",m,"pair checks",len(p)//2,"max score",max(p.values()),"saved openings",saved)


if __name__=='__main__':
    test('nested',nested(),2)
    test('three turns',turns(),1)
    for order in (1,-1):
        lines=Path(f'third_price{order}.log').read_text().splitlines()
        data=[tuple(map(int,s.split())) for s in lines[1:261]]
        assert Counter(t[1] for t in data)=={1:5,2:36,3:110,4:102,5:7}
        tests=[120,3662,2003]
        vals=[min(x for i,r,m,x,y in data),min(x for i,r,m,x,y in data if m>=20),min(y for i,r,m,x,y in data if m>=19)]
        assert vals==tests
        print("order",order,"ordinary, long, winner minima",*vals)
