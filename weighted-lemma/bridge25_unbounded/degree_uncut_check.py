"""Charges for uncut two-arm bundles. Exact millionths."""
import itertools
import sys

d = int(sys.argv[1])
assert d in (-1,1)

def rows():
    for soft,eight in itertools.product(range(-1,4),repeat=2):
        for first,second in itertools.product((1,2,3),repeat=2):
            mask = first+4*second
            options = []
            for i in range(4):
                b,f = int(i==eight),int(i==soft)
                cubic = int(bool(mask & (1<<i)))
                # Hard/soft status at exterior-to-high and exterior-to-middle turns.
                a = [(b,f,cubic,g,2-b-f-g) for g in range(2) if 0 <= 2-b-f-g <= 1]
                options.append(a if cubic else a[:1])
            yield from itertools.product(*options)

def check(R,positive):
    b = sum(r[0] for r in R)
    F = sum(r[1] for r in R)
    s = 3-2*F-b
    m = sum(r[2] for r in R)
    C = {}
    support = []
    for i,(bi,fi,c,g,h) in enumerate(R):
        if not c:
            continue
        bm,fm = R[i^1][:2]
        far = 6+2*(h+fm)+b-bm
        near = 21+2*g+b
        eta = 1 if bi else 2-2*fi
        cost = max(0,s-1)
        C[i] = min(6+eta,far-cost*int(positive!=i%2))
        support.extend([near-cost*int(positive==i%2)-C[i],
                        far-cost*int(positive!=i%2)-C[i]])
    p = reduction = 0
    for i,j in itertools.combinations(C,2):
        g,h = R[i][3:]
        t,u = R[j][3:]
        if i^j == 1:
            phi = 15+2*(h+u)+b
        elif i^j == 2:
            phi = 12+2*(g+t)+b
        else:
            p += 1
            phi = -3+2*max(g+R[i^2][1]+u,h+R[i^1][1]+t)+b
            v = max(0,(C[i]+C[j]-phi+1)//2)
            reduction += v
            support.append(phi-C[i]-C[j]+2*v)
            continue
        support.append(phi-C[i]-C[j])
    assert min(support)>=0

    ordinary = sum(-1 if c else 1-bi-2*fi for bi,fi,c,g,h in R)
    H = 1+ordinary+sum(C.values())-reduction-s
    A = sum(c*(1-bi) for bi,fi,c,g,h in R)
    B = sum((1-c)*bi for bi,fi,c,g,h in R)
    Z = sum((1-c)*fi for bi,fi,c,g,h in R)
    loss = sum(g if c else 4-fi for bi,fi,c,g,h in R)
    M = 16-Z
    price = (4*5642325+1492300*A+2446100*B+9000000*Z+3938400*H
             +2000000*loss+30900*(M-loss)+15450*(28+b-15*(4-m)))
    return (m,p),price,H

values = {}
for R in list(rows())[::d]:
    for high in (0,1)[::d]:
        key,price,H = check(R,high)
        values.setdefault(key,[]).append((price,H))
print('order',d,'tests',sum(len(v) for v in values.values()))
for key in sorted(values):
    V = values[key]
    print(key,'min price millionths',min(x for x,H in V),'min gain',min(H for x,H in V))
    assert min(x for x,H in V)>64000000
control = sum(x<=66000000 for V in values.values() for x,H in V)
print('fails after removing two',control)
assert control>0
