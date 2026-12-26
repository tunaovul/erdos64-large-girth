"""Build all decorated low two-terminal regions for one upper circle."""
from pathlib import Path
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixed_shapes import *
from runpy import run_path


def decorated(blocks):
    for m,s,g,x,y in tiles(blocks):
        candidates=[(a,b) for a,b in g.edges if g.degree(a)==g.degree(b)==2]
        def rec(h,used,edges):
            w=nx.get_node_attributes(h,'w')
            k=max(sum(4*w[j]-1 for j in P) for P in nx.all_simple_paths(h,x,y))-3*m
            if k>12:return
            for c in nx.simple_cycles(h):
                l=sum(w[v] for v in c)
                if 4*l-len(c)>=(4<<(l.bit_length()-1)):return
            yield m,k,h,x,y
            for i,(a,b) in enumerate(edges):
                if a in used or b in used:continue
                z=nx.relabel_nodes(h,{b:a})
                z.remove_edges_from(nx.selfloop_edges(z))
                z.nodes[a]["w"]=2
                yield from rec(z,used|{a,b},edges[i+1:])
        yield from rec(g,{x,y},candidates)


def write(fp,m,s,g,x,y):
    rank=g.size()-len(g)+1
    w=nx.get_node_attributes(g,'w')
    targets=[v for v in g if v not in (x,y) and g.degree(v)==2]
    ends=[v for v in g if v not in targets]
    threads=[]
    index={}
    for u in ends:
        for v in g[u]:
            i,j=u,v
            seq=[]
            while j in targets:
                seq.append(j)
                i,j=j,next(t for t in g[j] if t!=i)
            if u<j and seq:
                index.update({t:len(threads) for t in seq})
                threads.append(seq)
    sites=sum(threads,[])
    assert sorted(sites)==sorted(targets)
    @lru_cache(maxsize=None)
    def paths(a,b):
        return [(sum(w[v] for v in p),sum(4*w[v]-1 for v in p),set(p)) for p in nx.all_simple_paths(g,a,b)]
    print(m,s,rank,sum(306 if w[v]==1 else -156 for v in ends),len(sites),sum(12 if w[v]==1 else 7 for v in g),file=fp)
    for v in sites:
        def side(z):
            p=paths(v,z)
            return min(a for a,b,c in p),max(b for a,b,c in p)
        print(w[v],index[v],*side(x),*side(y),file=fp)
    for i,a in enumerate(sites):
        for j,b in enumerate(sites[:i]):
            p=paths(a,b)
            far=[]
            for c,d in ((x,y),(y,x)):
                for (h,l,S),(h1,l1,T) in product(paths(a,c),paths(b,d)):
                    if not S&T:far.append((h+h1,l+l1))
            assert far
            print(min(x[0] for x in p),max(x[1] for x in p),
                  min(x[0] for x in far),max(x[1] for x in far),file=fp)


if __name__=="__main__":
    order=int(sys.argv[1])
    blocks=run_path("../bridge25_series/double/fast.py")["allG"]
    tileset=list(decorated(blocks))[::order]
    assert len(tileset)==1066
    with open(f"mixed_tiles{order}.txt","w") as fp:
        print(len(tileset),file=fp)
        for tick in tileset:write(fp,*tick)
