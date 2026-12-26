"""Serialize the marked classes of MIXEDONE, with no slack approximations."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixed_one import choices,augment,graphs
import networkx as nx


def frames(order):
    for i,g in graphs(f"../bridge25_light/w{order}.txt"):
        r=g.size()-len(g)+1
        if r<2:continue
        for z in [[]]+list(choices(g)):
            aug=augment(g,z)
            if not aug:continue
            h,used=aug
            assert h.size()-len(h)+1==r+len(z)
            yield i,r,h,used


def emit(i,r,h,used,order):
    n=len(h)
    w=nx.get_node_attributes(h,"w")
    small=[]
    short=[]
    for c in nx.simple_cycles(h):
        m=sum(w[v] for v in c)
        if m<=10:small.append(c)
        elif m<=21:short.append(c)
    assert set(v for c in small for v in c)==used
    assert len(small)==h.size()-n+1-r
    p=sorted(h,reverse=order<0)
    print(i,r,n,len(small),len(short))
    print(*(w[v] for v in p))
    for c in (small+short):
        print(len(c),*(p.index(v) for v in c[::order]))


if __name__=="__main__":
    order=int(sys.argv[1])
    assert abs(order)==1
    data=list(frames(order))
    assert len(data)==393
    print(len(data))
    for args in data[::order]:
        emit(*args,order)
