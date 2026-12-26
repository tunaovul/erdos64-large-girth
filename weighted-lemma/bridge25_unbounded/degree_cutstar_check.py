"""Single cut with four exits. All monetary comparisons in millionths."""
import itertools
import sys

order = int(sys.argv[1])
assert order in (-1, 1)

# Circle x-u-b-y-v-a. The positive-spoke high is h.
I = 'ubva'
C = 'xubyva'
states = [(0,0,1,1), (0,1,0,1), (0,1,1,0),
          (1,0,0,1), (1,0,1,0), (1,1,0,0)]
# row = (eight, defect on circle, forward defect, backward defect)
def phi(r, s, t):
    def arc(i,j):
        pos = C.index(i)
        path = (C+C)[pos:(C+C).index(j,pos+1)+1]
        bottom = top = 0
        for k in path:
            if k in 'xy':
                bottom += 1
                top += 1
            else:
                b,f,g,h = r[k]
                top += 7+b
                bottom += 4-(g if k==i else h if k==j else f)
        return bottom,top
    arcs = [arc(s,t),arc(t,s)][::order]
    return 1-2*min(x for x,y in arcs)+max(y for x,y in arcs)

def caps(r, h):
    weight = {i:7+r[i][0] for i in I}
    weak = {i:0 if r[i][0] else 2*r[i][1]-1 for i in I}
    # Lower costs from an exit to the high and to the ordinary neighbour.
    N = {i:4-r[i][2 if i in 'ab' else 3] for i in I}
    M = {i:4-r[i][3 if i in 'ab' else 2] for i in I}
    s = -phi(r,'x','y')
    assert s==3-sum(b+2*f for b,f,g,k in r.values())
    def alone(i,x):
        # Absolute discount c, plus conversion from the former attachment.
        c = min(phi(r,i,k)-int(k==h)*max(0,s-1) for k in 'xy')
        return c+weak[i]-s*int(x==h)
    def attached(i,j):
        A = N['u']+N['v']+N[i]+2
        B = M['u']+M['v']+M[i]+4-r[j][1]+1
        base = weak['u']+weak['v']+weak[i]+2
        return base+sum(weight.values())+1-2*min(A,B)
    a,b = alone('a','x'),alone('b','y')
    ab = sum(weight[i]+weak[i]-2*N[i] for i in 'ab')
    p = sum(weight.values())+weak['u']+weak['v']-2*(N['u']+N['v'])
    pa,pb = attached('a','b'),attached('b','a')
    pab = (sum(weight.values())+sum(weak.values())+4
           -2*min(sum(N.values())+2,sum(M.values())))
    return [a,b,ab,p,min(pa,p),min(pb,p),min(pab,p,pa,pb)], -4-sum(weak.values()), sum(4-N[i] for i in I)

indices = list(range(1,8))[::order]
def assign(C):
    # Exhaust small downward perturbations. Verify each accepted combination
    # without relying on optimality or on the inverse transform.
    for d in range(7):
        for loss in itertools.combinations_with_replacement(indices,d):
            cap = {j:C[j-1]-loss.count(j) for j in indices}
            v = {k:sum(cap[j]*(2*((j&k).bit_count()%2)-1)
                       for j in indices) for k in indices}
            if any(n%4 for n in v.values()) or any(v[k]<0 for k in (3,5,6,7)):
                continue
            z = {k:n//4 for k,n in v.items()}
            assert all(z[k]>=0 for k in (3,5,6,7))
            for j in indices:
                assert sum(z[k] for k in indices if (k&j).bit_count()%2)<=C[j-1]
            return sum(z.values())
    raise AssertionError(C)

out = {}
for rows in itertools.product(states[::order],repeat=4):
    E,F = (sum(t[k] for t in rows) for k in (0,1))
    if E>1 or F>1:
        continue
    r = dict(zip(I[::order],rows))
    for high in 'xy'[::order]:
        limits,O,L = caps(r,high)
        G = assign(limits)+O
        value = (4*5642325+(4-E)*1492300+4*108150+3938400*G+2000000*L)
        assert value>=64000000
        out.setdefault((E,F),[]).append((value,G,L))
print('order',order,'tests',sum(map(len,out.values())))
for k,V in sorted(out.items()):
    print(k,'count',len(V),'minimum price',min(v for v,g,l in V),
          'minimum gain',min(g for v,g,l in V))
control = sum(v<67000000 for V in out.values() for v,g,l in V)
print('failures after removing three units',control)
assert control>0
