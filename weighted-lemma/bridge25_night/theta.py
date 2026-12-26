"""Isolated theta census. Run with assertions enabled and direction 1 or -1."""
import sys
from collections import defaultdict
from itertools import combinations
d = int(sys.argv[1])
assert d in (1, -1)

uu = dict(o=1, f=2, h=0)
lower = dict(o=4, f=6, h=1)
upper = dict(o=7, f=15, h=1)

def words(a,b,u):
    if u == 0:
        if a+b != 'hh':
            yield ''
        if a != 'h' and b != 'h':
            yield 'h'
        return
    for c in 'ohf'[::d]:
        if a+c != 'hh' and uu[c] <= u:
            for s in words(c,b,u-uu[c]):
                yield c+s

def fits(s):
    return sum(map(lower.get,s)) > 32 and sum(map(upper.get,s)) < 64

def census(p):
    seq = [s for x in range(6)[::d] for s in words(*p,x)]
    assert len(seq)==len(set(seq))
    # Increasing indices in the current ordering. Equal words may repeat.
    ok = [[j for j in range(i,len(seq)) if fits(p+x+seq[j])]
          for i,x in enumerate(seq)]
    for i,ij in enumerate(ok):
        for j in ij:
            for k in ok[j]:
                if k in ij:
                    yield seq[i],seq[j],seq[k]

def data(p,arms):
    w = p+''.join(arms)
    g = [[] for _ in w]
    v = 2
    for a in arms:
        r = [0]+list(range(v,v+len(a)))+[1]
        assert len(r)>2
        for x,y in zip(r,r[1:]):
            g[x].append(y)
            g[y].append(x)
        v += len(a)
    def walk(i,j,seen):
        if i==j:
            yield lower[w[j]],upper[w[j]]
            return
        for x in g[i][::d]:
            if x not in seen:
                for a,b in walk(x,j,seen|{x}):
                    yield lower[w[i]]+a,upper[w[i]]+b
    t = [i for i,x in enumerate(w) if x=='h' or i>=2]
    for i,j in combinations(t[::d],2):
        a,b = zip(*walk(i,j,{i}))
        yield i,j,2*min(a)-max(b)

def price(p,arms,h,o):
    a = ''.join(arms)
    r = (a+p).count('h')
    s = 81*(2*r+p.count('h')) + 96*(r-1+h*r)
    s -= 96*p.count('o')+356*p.count('f')
    s += min(68,96*(o-1))*a.count('o')
    s += min(-192,508+96*(o-9))*a.count('f')
    return s

def main():
    for p in ('oo','of','ff','fh','oh','hh')[::d]:
        out=defaultdict(lambda:[0,-999,-999,-999,999999,0])
        for arms in census(p):
            w=p+''.join(arms)
            r=w.count('h')
            if p=='hh':
                assert r>=2
                if r==2:
                    assert arms==('oooo',)*3
                if r<=5:
                    assert all(sum(map(uu.get,a))==4 for a in arms)
                out[min(6,r)][0]+=1
                continue
            if p=='oh' and r>=6:
                out['direct'][0]+=1
                assert 81*(2*r+1)>16*65
                continue
            assert p in ('oo','fh','oh')
            assert r>=2 and (p!='fh' or r>=4) and (p!='oh' or r==5)
            cH,cO=3,2 if p=='oh' else 8
            row=out['contract']
            row[0]+=1
            row[4]=min(row[4],price(p,arms,cH,cO))
            assert row[4]>16*65
            for i,j,score in data(p,arms):
                k=(w[i]!='h')+(w[j]!='h')
                row[1+k]=max(row[1+k],score)
                assert score<=1-(2-k)*cH-k*cO
                if score>1-(2-k)*(cH+1)-k*(cO+1):
                    row[5]+=1
        print(p,'total',sum(a[0] for a in out.values()))
        for k,row in sorted(out.items()):
            if k=='contract':
                print('  count, HH, HO, OO, payment, stronger failures',*row)
                assert row[1]<=-5
                if p=='oo':assert row[5]>0
            else:
                print(' ',k,row[0])
    a=('oooo',)*3
    tab={(min(i,j),max(i,j)):z for i,j,z in data('hh',a)}
    assert tab[0,1]==6
    for x in [0,1]:
        y=1-x
        c={i:(0,12,12,4)[::1-2*x][(i-2)%4] for i in range(2,14)}
        for i in c:
            assert tab[x,i]<=1-c[i]
            assert tab[y,i]<=6-9-c[i]
            for j in c:
                if j>i:assert tab[i,j]<=1-c[i]-c[j]
        assert any(tab[y,i]>6-9-c[i]-1 for i in c)
    print('two gathering directions OK, increasing every discount fails')
main()
