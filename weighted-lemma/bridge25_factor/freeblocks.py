"""Integer certificates for one complete U block or one free W class.
Run with assertions enabled in this directory, e.g. python3 -IB freeblocks.py 1.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter, defaultdict
from itertools import combinations
from math import ceil, floor
from runpy import run_path
import networkx as nx
from scipy.optimize import linprog
import numpy as np
from candidates import graphs, allroutes, merges
from restore import rank as gf2rank


def restoration(g, cut):
    small=[]
    for c in nx.simple_cycles(g):
        if sum(g.nodes[v]['w'] for v in c)<=cut:
            small.append({tuple(sorted((v,c[i-1]))) for i,v in enumerate(c)})
    columns=sorted({sum((tuple(sorted(e)) in c)<<i for i,c in enumerate(small)) for e in g.edges})
    r=g.size()-len(g)+1
    assert 0 not in columns and gf2rank(columns)==r
    for t in range(1,r+1):
        for a in combinations(columns,t):
            first=second=0
            for x in a:
                second|=first&x
                first|=x
            assert first!=second or gf2rank(a)<t
    return r


def weights(g, orders):
    sites,p=allroutes(g)
    assert len(sites)>=2
    for o in orders:
        y={v:max(p[v,x]//2 for x in sites if v!=x) for v in sites}
        if o:
            for v in sorted(sites,key=lambda v:(-y[v],o*v)):
                y[v]=max(p[v,x]-y[x]-1 for x in sites if x!=v)
        assert all(y[a]+y[b]+1>=cost for (a,b),cost in p.items())
        yield y


def low(g,r):
    w=nx.get_node_attributes(g,'w')
    cubic={1:168,2:-156}
    port={1:563,2:122}
    base=sum(cubic[w[v]] if g.degree(v)==3 else port[w[v]] for v in g)-162-1472*r
    best=-10**6
    for y in weights(g,[1,-1]):
        change=sorted(cubic[w[v]]-port[w[v]]-162*y[v] for v in y)
        best=max(best,base+sum(change[:2])+sum(min(0,x) for x in change[2:]))
    return best


def high(g,y,exits):
    r=g.size()-len(g)+1
    w=nx.get_node_attributes(g,"w")
    assert all(w[v]==1 for v in y)
    cyc=[]
    capacity=[]
    for c in nx.simple_cycles(g):
        m=sum(w[v] for v in c)
        if m<=21:
            cyc.append(set(c))
            capacity.append(63-4*m+len(c))
            assert capacity[-1]>=0
    singly={v:563 if v in y else 168 if w[v]==1 else -156 for v in g}
    raw=sum(singly.values())-162-1472*r
    A=[]
    profit=[]
    def use(s,a,cost,exit):
        if any(j>t for j,t in zip(a,capacity)):return
        A.append(a+[int(v in s) for v in g]+[-int(exit)])
        profit.append(sum(singly[v] for v in s)-cost)
    for v in y:
        use({v},[0]*len(cyc),168-162*y[v],True)
    for a,b in g.edges():
        if a in y and b in y:
            s={a,b}
            t=min(y[a],y[b])
            use(s,[int(a in c) for c in cyc],122,False)
            use(s,[int(a in c) for c in cyc],-156-162*(t+3),True)
            use(s,[9*int(a in c) for c in cyc],-200,False)
            use(s,[9*int(a in c) for c in cyc],-662-162*(t-1),True)
    for v in g:
        for a,b in combinations(g[v],2):
            if w[v]!=1 or a not in y or b not in y:continue
            s={a,b,v}
            if v in y:
                t=min(y[a],y[b],y[v])
                use(s,[6*int(v in c) for c in cyc],-480,False)
                use(s,[6*int(v in c) for c in cyc],-662-162*(t-2),True)
            else:
                use(s,[0 if v not in c else (6 if s<=c else 9) for c in cyc],-662,False)
    cap=capacity+[1]*len(g)+[-exits]
    result=linprog(cap,-np.array(A),-np.array(profit),method="highs")
    assert result.success
    scale=10**6
    z=[max(0,ceil(scale*x)+1) for x in result.x]
    z[-1]=max(0,floor(scale*result.x[-1])-1)
    # All integers are native Python integers from this point on.
    assert all(sum(x*t for x,t in zip(a,z))>=scale*p for a,p in zip(A,profit))
    return raw-sum(c*t for c,t in zip(cap,z))//scale


def theta(g):
    br=[v for v in g if g.degree(v)==3]
    assert len(br)==2
    arms=[set(p)-set(br) for p in nx.all_simple_paths(g,*br)]
    assert len(arms)==3 and len(set().union(*arms))==sum(map(len,arms))==len(g)-2
    w=nx.get_node_attributes(g,'w')
    assert sum(w.values())>=24
    assert max(sum(w[v] for v in c) for c in nx.simple_cycles(g))<=18
    assert min(map(len,arms))-sum(w[v]==1 for v in br)>=5


def main():
    order=int(sys.argv[1])
    assert order in (1,-1)
    blocks=run_path("../bridge25_series/double/fast.py")["allG"]
    assert len(blocks)==185
    u=defaultdict(list)
    for g in blocks:
        r=restoration(g,10)
        if r<2:continue
        for h in merges(g):
            if r>=6:
                assert r==6 and len(h)==34 and sum(h.nodes[v]["w"] for v in h)==35
            v=low(h,r)
            assert v>=0
            u[r].append(v)
    print("U ranks, sizes, least margins",[(r,len(a),min(a)) for r,a in sorted(u.items())])
    tab=list(graphs(f"../bridge25_light/w{order}.txt"))
    assert len(tab)==260
    w=defaultdict(list)
    special=[]
    for i,g in tab:
        r=restoration(g,21)
        if r<2:continue
        assert r<=5
        choices=list(weights(g,[0,1,-1]))
        cost=high(g,choices[0],2)
        if cost<0:cost=max(cost,max(high(g,y,2) for y in choices[1:]))
        if cost>=0:
            w[r].append(cost)
            continue
        assert r==2
        theta(g)
        costs=[cost]+[max(high(g,y,j) for y in choices) for j in (3,4,5)]
        assert all(v+184*t>=0 for v,t in zip(costs,[10,5,2,0]))
        special.append((i,costs))
    print("W ranks, sizes, least margins",[(r,len(a),min(a)) for r,a in sorted(w.items())])
    print("W exceptional theta indices and margins at 2,3,4,5",special)
    print("All certificates checked.")


if __name__=="__main__":
    main()
