import networkx as nx
from collections import defaultdict,Counter
from pathlib import Path
from ast import literal_eval
from itertools import combinations


def allroutes(g):
    neigh={v:list(g[v]) for v in g}
    weight=nx.get_node_attributes(g,"w")
    sites=[v for v in g if g.degree(v)==2]
    p={}
    for i,v in enumerate(sites):
        res={w:[1000,-1000] for w in sites[i+1:]}
        def go(x,mask,a,b):
            a+=4*weight[x];b+=4*weight[x]-1
            if x in res:
                res[x][0]=min(res[x][0],a)
                res[x][1]=max(res[x][1],b)
            for w in neigh[x]:
                if not mask&(1<<w):go(w,mask|1<<w,a,b)
        go(v,1<<v,0,0)
        for x,(a,b) in res.items():
            p[v,x]=p[x,v]=a-b
    return sites,p


def graphs(path):
    for i,line in enumerate(Path(path).read_text().splitlines()):
        r,dbl,e=literal_eval(line)
        g=nx.Graph(e)
        nx.set_node_attributes(g,{v:2 if v in dbl else 1 for v in g},'w')
        yield i,g


def merges(g):
    C=[set(c) for c in nx.simple_cycles(g)]
    W=nx.get_node_attributes(g,"w")
    L=[sum(W[v] for v in c) for c in C]
    spare=[4*(1<<(m.bit_length()-1))-1-4*m+len(c) for c,m in zip(C,L)]
    cand=[(x,y) for x,y in g.edges if g.degree(x)==g.degree(y)==2]
    def rec(i,used,slack,merged):
        if merged:
            rep={y:x for x,y in merged}
            f=nx.relabel_nodes(g,rep)
            f.remove_edges_from(nx.selfloop_edges(f))
            nx.set_node_attributes(f,{v:2 for v in rep.values()},'w')
            yield f
        else:yield g
        for j in range(i,len(cand)):
            x,y=cand[j]
            if x in used or y in used:continue
            a=[t-(x in c) for t,c in zip(slack,C)]
            if min(a)>=0:yield from rec(j+1,used|{x,y},a,merged+[(x,y)])
    yield from rec(0,set(),spare,[])


def pre(g,mode):
    w=nx.get_node_attributes(g,"w")
    rank=g.number_of_edges()-len(g)+1
    if mode==0:
        e={1:168,2:-156}
        p={1:563,2:122}
        unit=162
    if mode==1:
        e={1:306,2:-156}
        p={1:632,2:122}
        unit=162
    if mode==2:
        e={1:345,2:-184}
        p={1:644,2:115}
        unit=184
    sites,prices=allroutes(g)
    base=-unit-1472*rank+sum(e[w[v]] if g.degree(v)==3 else p[w[v]] for v in g)
    if len(sites)<2:return base
    best=-10**6
    for order in [1,-1]:
        y={v:max(prices[v,j]//2 for j in sites if v!=j) for v in sites}
        for v in sorted(sites,key=lambda v:(-y[v],order*v)):
            y[v]=max(prices[v,j]-y[j]-1 for j in sites if v!=j)
        delta=sorted(e[w[v]]-p[w[v]]-unit*y[v] for v in sites)
        need=base+sum(delta[:2])+sum(min(0,x) for x in delta[2:])
        best=max(best,need)
    return best


if __name__=='__main__':
    stats=defaultdict(list)
    for i,g in graphs("u_raw.txt"):
        r=g.number_of_edges()-len(g)+1
        for h in merges(g):
            m=sum(nx.get_node_attributes(h,'w').values())
            n=len(h)
            stats[r].append((i,m,n,pre(h,0),pre(h,1)))
    for r,lst in sorted(stats.items()):
        print(r,len(lst))
        for pos in [3,4]:
            fail=[x for x in lst if x[pos]<0]
            print(len(fail),Counter(x[1] for x in fail),sorted(fail,key=lambda x:x[pos])[:4])
