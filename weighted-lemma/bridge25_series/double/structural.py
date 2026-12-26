from pathlib import Path
from itertools import product
import runpy
data=runpy.run_path(str(Path(__file__).with_name('fast.py' if __import__("sys").argv[1]=="1" else "metric.py")))
globals().update({x:data[x] for x in ['nx','combinations','allG','paths','allowed','order','Counter','defaultdict']})
def sites(G):
    for x in G:
        if G.degree(x)==2:
            yield (x,)
            for y in G[x]:
                if y>x and G.degree(y)==2: yield (x,y)

def valid(G):
    tight=[]
    for C in nx.simple_cycles(G):
        m=sum(G.nodes[a]['w'] for a in C)
        slack=(4<<(m.bit_length()-1))-1-4*m+len(C)
        assert slack>=0
        if slack<=2:tight.append((set(C),slack))
    def okay(A):
        return all(sum(z[0] in C for z in A if len(z)==2)<=s for C,s in tight)
    return okay

def merge(G,sites):
    # Joining exit sites forces use of the entire one- or two-unit site.
    F=G.copy()
    for x in sites:
        if len(x)==2:
            u,v=x
            y,=[a for a in F[v] if a!=u]
            assert y not in F[u]
            F.remove_node(v)
            F.add_edge(u,y)
            F.nodes[u]['w']=2
    return F
def P(G,A,B):
    return set(paths(merge(G,[A,B]),A[0],B[0]))

def graph(G):
    okay=valid(G)
    H=nx.Graph()
    for x,y in combinations(sites(G),2):
        if set(x)&set(y) or not okay([x,y]):continue
        V=P(G,x,y)
        lo,hi=min(V)[0],max(V)[0]
        assert max([b-a for a,b in zip(sorted(c for c,h in V),sorted(c for c,h in V)[1:])]+[0])<=11
        if any(all(allowed(c+b,h) for c,h in V) for b in range(max(17-lo,0),22-lo)):
            assert hi-lo<=4
            H.add_edge(x,y,m=lo,g=hi-lo)
    return H

def summary(G,H):
    k=G.size()-len(G)+1
    n=sum(G.nodes[x]['w'] for x in G)
    return (n,k,n-len(G))
def branch(G,H):
    for x in H:
        for y,z in combinations(H[x],2):
            if set(y)&set(z) or not valid(G)([x,y,z]):continue
            # delete minimised x contribution only once across the two visits, all endpoints counted
            l=H[x][y]; r=H[x][z]
            d=l['m']+r['m']-min(P(G,y,z))[0]-1
            if d+l['g']+r['g']<=7:yield (d,l['g'],r['g'],tuple(map(len,(x,y,z))))
            if z in H[y]:yield ('triple',tuple(map(len,(x,y,z))))
def test():
    Q=[(G,graph(G)) for G in allG]
    assert sum(len(G)==sum(G.nodes[x]['w'] for x in G) for G in allG)==46
    maxm,gaps=0,0
    passed=joint=0
    boxes=Counter()
    for G,H in Q:
        ok=valid(G)
        for x,y in combinations(sites(G),2):
            if set(x)&set(y) or not ok([x,y]):continue
            D=sorted(c for c,h in P(G,x,y))
            maxm=max(maxm,min(D))
            gaps=max(gaps,max([c-b for b,c in zip(D,D[1:])]+[0]))
        for (x,y),(z,w) in combinations(H.edges,2):
            if set(x+y)&set(z+w) or not ok([x,y,z,w]):continue
            F=merge(G,[x,y,z,w])
            def ways(x,y,z,w):
                lens=set()
                for P0 in nx.all_simple_paths(F,x[0],y[0]):
                    if z[0] in P0 or w[0] in P0:continue
                    for Q0 in nx.all_simple_paths(F.subgraph(set(F)-set(P0)),z[0],w[0]):
                        V=P0+Q0
                        c=sum(F.nodes[a]['w'] for a in V)
                        lens.add((c,c-len(V)))
                return lens
            L=ways(x,y,z,w)
            if L:
                joint+=1
                assert min(L)[0]==H[x][y]['m']+H[z][w]['m']
            def outside(X,Y):
                P0=set(paths(F,X[0],Y[0]))
                m=min(P0)[0]
                return [b for b in range(17-m,22) if all(allowed(b+c,h) for c,h in P0)]
            K=ways(x,z,y,w)|ways(x,w,z,y)
            for i,j in product(outside(x,y),outside(z,w)):
                if i+j+sum(map(len,[x,y,z,w]))>21:continue
                passed+=1
                if K and all(allowed(c+i+j,h) for c,h in K):
                    print('double case',summary(G,H),x,y,z,w,i,j,K)
                    boxes[summary(G,H)]+=1
        for a in nx.enumerate_all_cliques(H):
            if len(a)<3 or sum(map(len,a))!=len(set(sum(a,()))) or not ok(a):continue
            assert G.size()==len(G)
    print('max min mass, step',maxm,gaps,'simultaneous',joint,'preliminary',passed,'passed',boxes)
    assert maxm==11 and gaps==8 and joint==258 and passed==104 and not boxes and len(Q)==185

    Q=[(G,H) for G,H in Q if len(H)]
    assert len(Q)==13
    print('eligible',len(Q),Counter(summary(G,H) for G,H in Q))
    groups=defaultdict(set)
    for G,H in Q:
        for a in branch(G,H):groups[summary(G,H)].add(a)
    assert all(k[0]==5 or all(t[0]=='triple' for t in A) for k,A in groups.items())
    assert all(k[0] in [5,9,10] for k in groups)
    for a,b in sorted(groups.items()):print(a,len(b),sorted(b,key=str)[:18])
    print(sorted(Counter((min(len(x),len(y)),max(len(x),len(y)),d['m'],d['g']) for G,H in Q for x,y,d in H.edges(data=True)).items()))
if __name__=='__main__':test()
