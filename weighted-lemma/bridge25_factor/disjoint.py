"""Triple contact test for distinct upper classes meeting only inside a nonpentagon."""
from runpy import run_path
import sys
from functools import lru_cache
from itertools import product,combinations
from collections import Counter,defaultdict
import networkx as nx


def blocks():
    tools=run_path("../bridge25_series/double/structural.py")
    for i,g in enumerate(tools["allG"]):
        if sum(g.nodes[v]['w'] for v in g)>19:continue
        h=tools["graph"](g)
        if h and len(g)>5:yield i,g,h,tools


def packs(g,h,t,level=3):
    opt=[]
    valid=t['valid'](g)
    allowed=t['allowed']
    for p in h.edges:
        q=t['merge'](g,p)
        paths=list(t['paths'](q,p[0][0],p[1][0]))
        m=min(w for w,d in paths)
        for b in range(17-m,22-m):
            if all(3*(w+b)+d<=63 for w,d in paths):opt.append((p,b))
    @lru_cache(None)
    def cross(p,q):
        f=t['merge'](g,p+q)
        def ways(a,b,c,d):
            for l in nx.all_simple_paths(f,a[0],b[0]):
                seen=set(l)
                if seen.intersection((c[0],d[0])):continue
                for r in nx.all_simple_paths(f,c[0],d[0]):
                    if not seen.intersection(r):
                        w=sum(f.nodes[v]["w"] for v in l+r)
                        yield w,w-len(l+r)
        return set(ways(p[0],q[0],p[1],q[1]))|set(ways(p[0],q[1],p[1],q[0]))
    def fit(p,q):
        (a,u),(b,v)=p,q
        if set(sum(a,()))&set(sum(b,())):return False
        if not valid(a+b):return False
        return all(33<=x+u+v and 3*(x+u+v)+d<=127 for x,d in cross(a,b))
    def gen(s,items):
        if len(s)>=2:yield tuple(s)
        if len(s)>=level:return
        for i,y in enumerate(items):
            if s and not valid(sum((a for a,u in s),())+y[0]):continue
            yield from gen(s+[y],[x for x in items[i+1:] if fit(y,x)])
    yield from gen([],opt)


def triple(g,opts,t):
    f=t['merge'](g,sum((p for p,b in opts),()))
    n=max(f)+1
    for (x,y),b in opts:
        f.add_node(n,w=b)
        f.add_edge(x[0],n)
        f.add_edge(n,y[0])
        n+=1
    for c in nx.simple_cycles(f):
        if sum(v>=n-3 for v in c)<3:continue
        m=sum(f.nodes[v]['w'] for v in c)
        j=sum(f.nodes[v]['w']-1 for v in c if v<n-3)
        if not t['allowed'](m,j):return False
    return True


def control():
    n=9
    g=nx.cycle_graph(n)
    tests=[(0,3,13),(5,1,15),(6,2,14)]
    for a,b,d in tests[:2]:
        nx.add_path(g,[a,*range(n,n+d),b])
        n+=d
    pair=sorted(len(c) for c in nx.simple_cycles(g))
    assert all(1<<(m.bit_length()-1)<m and 3*m<4<<(m.bit_length()-1) for m in pair)
    a,b,d=tests[2]
    nx.add_path(g,[a,*range(n,n+d),b])
    new=sorted(len(c) for c in nx.simple_cycles(g) if 9 in c and 22 in c and n in c)
    assert any(42<m<65 for m in new)
    print("positive pair",pair,"three-link obstruction",new)


if __name__=='__main__':
    control()
    data={}
    for i,g,h,t in blocks():
        z=Counter()
        for opts in packs(g,h,t):
            z[len(opts)]+=1
            if len(opts)==3 and triple(g,opts,t):
                if not z['pass']:print(i,opts)
                z['pass']+=1
        print(i,t['summary'](g,h),z,flush=True)
        assert not z['pass']
        if z:data[t['summary'](g,h)]=(z[2],z[3])
    assert data=={(11,2,0):(29,0),(9,1,0):(1710,1755),(10,1,0):(855,715)}
