"""Generate necessary low contact diagrams for the two-three slice."""
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
import networkx as nx


def theta(ends,arms):
    g=nx.Graph()
    g.add_node(0,r=ends)
    g.add_node(1,r=ends)
    for arm in arms:
        p=[0]
        for v in arm:
            p.append(len(g))
            g.add_node(p[-1],r=v)
        nx.add_path(g,p+[1])
    return g


def light(n=4):
    return [(7,)*i+(3,)+(7,)*(n-1-i) for i in range(n)]


def bases():
    for j in [1,2]:
        g=nx.cycle_graph(10)
        for i in g:g.nodes[i]['r']=3 if i==0 or i==j else 7
        if j==1:yield 'adjT',g
    for t in range(2,6):
        g=nx.cycle_graph(10)
        for i in g:g.nodes[i]['r']=3 if i==0 or i==t else 7
        yield 'T',g
    for l in [(3,3,15,7,7,7,7,7,7),(3,3,7,15,7,7,7,7,7),(3,3,7,7,15,7,7,7,7),(3,3,7,7,7,15,7,7,7)]:
        g=nx.cycle_graph(9)
        for i in g:g.nodes[i]['r']=l[i]
        yield 'J',g
    yield 'TTT3',theta(3,[(7,)*4]*3)
    for arms in product(light(),repeat=3):
        if arms[0]<=arms[1]<=arms[2]:
            yield 'TTT7',theta(7,arms)
    for a,b in product(light(),repeat=2):
        if a<=b:
            yield 'TII',theta(7,[a,b,(7,7,7)])
            for c in permutations((3,7,15)):
                yield 'TJJ7',theta(7,[a,b,c])
    for c in set(permutations((7,7,15))):
        yield 'TJJ3',theta(3,[(7,)*4,(7,)*4,c])


def attach(g,s,t,pat):
    h=g.copy()
    p=[s]
    for v in pat:
        p.append(len(h))
        h.add_node(p[-1],r=v)
    nx.add_path(h,p+[t])
    return h


def xforms():
    g=nx.cycle_graph(9)
    for i in g:g.nodes[i]['r']=3 if i==0 else 7
    for i in range(1,7):
        for pat in [(3,7),(7,3)]:
            yield 'PIT',attach(g,i,i+2,pat)
    for name,h in bases():
        if name=='TII':
            for pat in [(3,7),(7,3)]:
                yield 'PTII',attach(h,10,12,pat)


def unique():
    d=defaultdict(list)
    matcher=nx.algorithms.isomorphism.categorical_node_match('r',None)
    def accept(g,name):
        members=d[name]
        key=nx.weisfeiler_lehman_graph_hash(g,node_attr='r',iterations=6)
        for prev,h in members:
            if key==prev and nx.is_isomorphic(g,h,node_match=matcher):
                return False
        members.append((key,g))
        return True
    # Construct a palette with one marked edge per possible loose side.
    edges=defaultdict(list)
    counts=Counter()
    for name,g in list(bases())+list(xforms()):
        if not accept(g,name):continue
        counts[name]+=1
        if name not in ('adjT','T','J'):yield name,g
        if name not in ('adjT','T','J','TTT7'):continue
        for s,t in g.edges():
            if any(g.degree(v)!=2 for v in (s,t)):continue
            if g.nodes[s]['r']>g.nodes[t]['r']:s,t=t,s
            if g.nodes[s]['r']!=3:continue
            if g.nodes[t]['r'] not in (3,7):continue
            if name=='J' and g.nodes[t]['r']!=3:continue
            for i,j in [(s,t),(t,s)] if g.nodes[t]['r']==3 else [(s,t)]:
                aux=g.copy()
                aux.nodes[i]['r']+=100
                aux.nodes[j]['r']+=200
                if accept(aux,'mark'+name):
                    edges[g.nodes[j]['r']].append((name,g,i,j))
    for side in edges.values():
        for k,(x,g,i,j) in enumerate(side):
            for y,h,s,t in side[k:]:
                if x==y=='J':continue
                label=x+'_'+y
                z=nx.compose(g,nx.relabel_nodes(h,{v:i if v==s else j if v==t else v+len(g) for v in h}))
                z=nx.convert_node_labels_to_integers(z)
                if accept(z,label):yield label,z

if __name__=='__main__':
    X=list(unique())
    print(Counter(name for name,g in X))
    for name,g in X:
        assert min(d for v,d in g.degree)>=2 and max(d for v,d in g.degree)==3
        for c in nx.simple_cycles(g):
            a=sum({3:2,7:4,15:6}[g.nodes[v]['r']] for v in c)
            b=sum(g.nodes[v]['r'] for v in c)
            if any(a<=k<=b for k in [16,32,64,128,256]):print(name,'fails',len(c),a,b)
