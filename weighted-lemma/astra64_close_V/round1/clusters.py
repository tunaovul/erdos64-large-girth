import networkx as nx
import sys
from collections import defaultdict
low,cap,order=map(int,sys.argv[1:])
r=range if order==1 else lambda *args:reversed(range(*args))
def allowed(d):
    return d>=low and ((d>(1<<(d.bit_length()-1)) and d*3<(2<<d.bit_length())) if order==1 else all(not (2*d<=1<<i<=3*d) for i in range(2,d.bit_length()+2)))
def paths(G,u,v):
    if order==1:
        stack=[(u,{u})]
        while stack:
            x,s=stack.pop()
            for y in G[x]:
                if y==v: yield len(s)
                elif y not in s: stack.append((y,s|{y}))
    else:
        for p in nx.all_simple_paths(G,u,v):yield len(p)-1
seen=defaultdict(list)
tot=0
stats=defaultdict(int)
exceptions=0
def explore(G):
    global tot,exceptions
    n=len(G)
    q=G.number_of_edges()-n+1
    hashkey=(n,q,nx.weisfeiler_lehman_graph_hash(G,iterations=5))
    if any(nx.is_isomorphic(G,H) for H in seen[hashkey]):return
    seen[hashkey].append(G)
    tot+=1
    D=nx.diameter(G)
    stats[q,n,D]+=1
    if tot%100==0 or n>200:print(tot,q,n,D,len(stats),flush=True)
    if n>220 or tot>10000:raise ValueError()
    for u in r(n):
        if G.degree(u)>2:continue
        for v in r(u):
            if G.degree(v)>2:continue
            A=set(paths(G,u,v))
            d=min(A)
            for l in r(1+(v in G[u]),max(cap-d,(cap-2)//2)+1):
                if not all(allowed(x+l) for x in A):continue
                if d+l>cap:
                    exceptions+=1
                    print("possible unaccounted multiple ears",l,d,n,q,flush=True)
                    continue
                J=G.copy()
                nx.add_path(J,[u,*range(n,n+l-1),v])
                explore(J)
assert allowed(5 if low<=5 else low)
for i in r(low,cap+1):
    if allowed(i):explore(nx.cycle_graph(i))
print('DONE',tot,'exceptions',exceptions)
for k,v in sorted(stats.items()):print(*k,v)
