"""Verify size cutoff without struct logs. No merges of unmarked sites."""
from runpy import run_path
from collections import Counter,defaultdict
from itertools import combinations
import networkx as nx, sys
order=int(sys.argv[1])
G=run_path('../bridge25_series/double/fast.py')['allG']
assert len(G)==185
def certify(g):
    W=nx.get_node_attributes(g,'w')
    D={v for v in g if len(g[v])==2}
    assert all(W[v]==1 for v in D)
    slack=[]
    for c in nx.simple_cycles(g):
        m=sum(W[x] for x in c)
        slack.append((set(c),(4<<(m.bit_length()-1))-1-4*m+len(c)))
    site=[frozenset([i]) for i in D]+[frozenset([i,j]) for i,j in g.edges if i in D and j in D]
    valid={}
    for x,y in combinations(site,2):
        if x&y:continue
        if all((len(x)==2 and x<=C)+(len(y)==2 and y<=C)<=b for C,b in slack):
            valid[frozenset([x,y])]=[999,0]
    adj={v:tuple(g[v])[::order] for v in g}
    for u in sorted(D)[::order]:
        def walk(p,m):
            v=p[-1]
            if v in D and v!=u:
                for x in ([frozenset([u]),frozenset(p[:2])]):
                    for y in ([frozenset([v]),frozenset(p[-2:])]):
                        row=valid.get(frozenset([x,y]))
                        if row is None:continue
                        row[0]=min(row[0],m)
                        row[1]=max(row[1],4*m-len(p)+len(x)+len(y)-2)
            for z in adj[v]:
                if z not in p:walk(p+[z],m+W[z])
        walk([u],1)
    assert all(m<999 for m,b in valid.values())
    return [(m,b-3*m) for m,b in valid.values()]
passed=Counter()
seen=Counter()
best=999
for g in G:
    n=sum(nx.get_node_attributes(g,'w').values())
    tests=certify(g)
    for m,s in tests:
        assert 0<=s and m<=11
        if n>19:best=min(s,best)
    kept=[(m,s) for m,s in tests if s<=12]
    if n==5:assert sorted(kept)==[(2,9)]*5+[(3,3)]*5
    if kept:passed[n]+=1
    seen[n>19]+=len(tests)
print('tested compatible pairs by mass>19',seen,'passing types by mass',sorted(passed.items()),'min s above 19',best)
assert max(passed)<=19 and sum(passed.values())==13
