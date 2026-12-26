"""Metric blocks in the 5,9,10 bands. Keep every unbranched site split into units."""
from collections import Counter, defaultdict
from itertools import combinations
import sys
import networkx as nx

order=int(sys.argv[1])
assert order in (-1,1)
def allowed(c,h):
    if order==1:
        if c<5:return False
        k=1<<(c.bit_length()-1)
        return k<c and 3*c+h<4*k
    return c>=5 and all(not 2*c<=2**i<=3*c+h for i in range(2,c.bit_length()+3))

def paths(G,u,v):
    if order==-1:
        for P in nx.all_simple_paths(G,u,v):
            yield sum(G.nodes[i]['w'] for i in P),sum(G.nodes[i]['w']-1 for i in P)
        return
    S=[(u,{u},G.nodes[u]['w'])]
    while S:
        a,P,m=S.pop()
        for x in G[a]:
            if x in P: continue
            t=m+G.nodes[x]['w']
            if x==v:yield t,t-len(P)-1
            else:S.append((x,P|{x},t))

def setup(G):
    return nx.convert_node_labels_to_integers(G,ordering='sorted')

def condense(G,u):
    # Each candidate is represented exactly once by using the smaller site first.
    yield G,u,None
    for v in G[u]:
        if u>v or G.degree(v)!=2:continue
        y,=[x for x in G[v] if x!=u]
        if G.has_edge(u,y):continue
        J=G.copy()
        J.remove_node(v)
        J.add_edge(u,y)
        J.nodes[u]['w']=2
        yield J,u,v

seen=defaultdict(list)
def add(G):
    s=sum(G.nodes[x]['w'] for x in G)
    q=G.size()-len(G)+1
    key=(s,q,len(G),nx.weisfeiler_lehman_graph_hash(G,node_attr='w',iterations=5))
    if any(nx.is_isomorphic(G,J,node_match=lambda a,b:a['w']==b['w']) for J in seen[key]):return
    seen[key].append(G)
    assert s<100
    spots=[x for x in G if G.degree(x)==2]
    n=max(G)+1
    tight=[]
    for C in nx.simple_cycles(G):
        m=sum(G.nodes[a]['w'] for a in C)
        slack=(4<<(m.bit_length()-1))-1-4*m+len(C)
        assert slack>=0
        if slack<=1:tight.append((set(C),slack))
    for u,v in list(combinations(spots,2))[::order]:
        for H,x,r in condense(G,u):
            if r==v:continue
            for J,y,t in condense(H,v):
                if t==u:continue
                if len(J)!=len(G):
                    if any((r in C)+(t in C)>d for C,d in tight):continue
                A=set(paths(J,x,y))
                m=min(c for c,h in A)
                # At least two off-block ears on a short cycle force one with at most 3 interior units.
                for b in list(range(int(J.has_edge(x,y)),1+max(10-m,3)))[::order]:
                    if not all(allowed(c+b,h) for c,h in A):continue
                    if m+b>10:raise RuntimeError(('uncovered',m,b,s,q))
                    F=J.copy()
                    nx.add_path(F,[x,*range(n,n+b),y])
                    for a in range(n,n+b):F.nodes[a]['w']=1
                    add(setup(F))
for s in (5,9,10)[::order]:
    G=nx.cycle_graph(s)
    nx.set_node_attributes(G,1,'w')
    add(G)
allG=[G for L in seen.values() for G in L]
print('total',len(allG))
print('summary by rank, number of double branch points and mass')
print(sorted(Counter((G.size()-len(G)+1,sum(G.nodes[x]['w']-1 for x in G),sum(G.nodes[x]['w'] for x in G)) for G in allG).items()))
