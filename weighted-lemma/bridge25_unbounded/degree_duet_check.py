"""Two touching three-high classes, up to two copies per arm."""
import itertools
import sys

order = int(sys.argv[1])
assert order in (-1,1)
layouts = ('XabYcZ*','XaYbcZ*','XaYbZc*')
rename = str.maketrans('abcYZ','defPQ')
def options(i,j):
    A = layouts[i]
    B = layouts[j].translate(rename)
    extra = []
    if i<2:
        extra.append('XYZ'[i]+'gh'+'XYZ'[i+1])
    if j<2:
        extra.append('XPQ'[j]+'ik'+'XPQ'[j+1])
    for flags in itertools.product((0,1)[::order],repeat=len(extra)):
        yield ['X*',A,B]+[e for f,e in zip(flags,extra) if f]

def paths(G,u,v):
    def walk(path):
        if path[-1]==v:
            a=b=0
            for p,i in enumerate(path):
                if i=='*':
                    b+=7
                    a+=4-int('X' in (path[p-1],path[p+1]))
                elif i.isupper():
                    a+=1
                    b+=1
                else:
                    a+=4-int(i in (u,v))
                    b+=7
            yield a,b
        else:
            for z in sorted(G[path[-1]],reverse=order<0):
                if z not in path:
                    yield from walk(path+z)
    return list(walk(u))

total = layouts_count = control = largest = 0
for i,j in itertools.product(range(3)[::order],repeat=2):
    for pieces in options(i,j):
        layouts_count+=1
        G = {u:set() for u in ''.join(pieces)}
        for part in pieces:
            for u,v in zip(part,part[1:]):
                G[u].add(v)
                G[v].add(u)
        charged = 'Z' if i==0 else 'Q' if j==0 else 'X'
        assert len(G[charged])<4
        T = sorted(set(G)-{'*'})[::order]
        for u,v in itertools.combinations(T,2):
            data = paths(G,u,v)
            top = sorted(set(b for a,b in data))
            gap = max([0]+[r-l for l,r in zip(top,top[1:])])
            largest=max(gap,largest)
            assert gap<=38
            phi = 1-2*min(a for a,b in data)+max(top)
            need = 10*int(charged in (u,v))+(2+int(len(pieces)>3))*(u.islower()+v.islower())
            assert phi>=need
            total+=1
            control+=int(phi<need+2)
print('order',order,'layouts',layouts_count,'pairs',total)
print('largest gap',largest,'failures raising each price by two',control)
assert control>0
