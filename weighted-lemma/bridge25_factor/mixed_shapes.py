"""Elementary variable tiles on a single upper circle."""
from pathlib import Path
from ast import literal_eval
from itertools import product,combinations
from collections import Counter,defaultdict
import networkx as nx


def seeds(path="u_raw.txt"):
    for line in Path(path).read_text().splitlines():
        r,dbl,e=literal_eval(line)
        g=nx.Graph(e)
        nx.set_node_attributes(g,{v:(2 if v in dbl else 1) for v in g},"w")
        yield g


def tiles(blocks):
    distinct=defaultdict(list)
    eq=nx.algorithms.isomorphism.categorical_node_match(["w","flag"],[1,0])
    for g in blocks:
        if sum(data["w"] for v,data in g.nodes(data=True))>19:continue
        sites=[(v,) for v in g if g.degree(v)==2]
        sites+=[(v,w) for v,w in g.edges if g.degree(v)==g.degree(w)==2]
        for u,v in combinations(sites,2):
            if set(u)&set(v):continue
            h=nx.relabel_nodes(g,{e[1]:e[0] for e in (u,v) if len(e)>1})
            h.remove_edges_from(nx.selfloop_edges(h))
            x,y=u[0],v[0]
            h.nodes[x]["w"]=len(u)
            h.nodes[y]["w"]=len(v)
            w=nx.get_node_attributes(h,'w')
            if any((4<<((m:=sum(w[i] for i in c)).bit_length()-1))<=4*m-len(c) for c in nx.simple_cycles(h)):continue
            p=[(sum(w[i] for i in a),len(a)) for a in nx.all_simple_paths(h,x,y)]
            m=min(t for t,b in p)
            s=max(4*t-b for t,b in p)-3*m
            if s>12:continue
            for a,b in [(x,y),(y,x)]:
                t=h.copy()
                t.nodes[a]["flag"]=1
                t.nodes[b]["flag"]=2
                key=(m,s,t.size(),len(t),len(u)+len(v))
                if any(nx.is_isomorphic(t,c,node_match=eq) for c in distinct[key]):continue
                distinct[key].append(t)
                yield m,s,t,a,b


if __name__=="__main__":
    hist=Counter((m,s) for m,s,h,a,b in tiles(seeds()))
    print(hist,sum(hist.values()))
    for n in (17,18,19,20,21):
        room=63-3*n
        Q=defaultdict(int)
        Q[0,0,0]=1
        for k in range(n):
            for z in range(room+1):
                for t in range(10):
                    c=Q[k,z,t]
                    if not c:continue
                    Q[k+1,z,t]+=c
                    for (m,s),r in hist.items():
                        if z+s<=room:Q[k+m,z+s,t+1]+=c*r
        print(n,[sum(Q[n,j,a] for j in range(room+1)) for a in range(1,6)])
