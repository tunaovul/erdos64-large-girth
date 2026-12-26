"""Run with python3 -I work/independent.py 1 or -1. Word recursion and path formulas."""
from pathlib import Path
from itertools import combinations
from collections import defaultdict
import runpy
helper=runpy.run_path(str(Path(__file__).with_name('passages.py')))
walk,between,phi=[helper[n] for n in ('walk','between','phi')]
def grow(p,u,prev):
    if not u and not (p==prev=='h'):
        yield ''
    for t in walk('hof'):
        if t==prev=='h': continue
        rest=u-{'h':0,'o':1,'f':2}[t]
        if rest>=0:
            for r in grow(p,rest,t):
                yield t+r

def compatible(p,x,y):
    # U=8 so the surrogate lower sum is 32+t-2f and upper sum 56+t+f.
    h=x.count('h')+y.count('h')+2*(p=='h')
    f=x.count('f')+y.count('f')
    return 2*f<h and h+f<8
def layouts(p):
    words=list(grow(p,3 if p=='o' else 4,p))
    def extend(arms,d):
        if len(arms)==(3 if p=='o' else 4):
            if d>=2: yield arms
            return
        for w in words:
            k=w.count('h')
            if p=='h' and (k>1 or d+k>2): continue
            if d+k>4 or (arms and w<arms[-1]): continue
            if all(compatible(p,w,x) for x in arms):
                yield from extend(arms+[w],d+k)
    yield from extend([],0)

def verify():
    rows=defaultdict(lambda:[0,0,1000,1000,1000,0])
    published={('o',2,0):(30,19,24),('o',3,0):(11,17,23),('o',4,0):(9,15,22),
               ('o',4,1):(13,21,27),('h',2,0):(23,21,12),('h',2,1):(28,22,13)}
    tight=defaultdict(lambda:[0]*3)
    raised=[0]*3
    direct=0
    for p in walk('oh'):
        for arms in layouts(p):
            word=''.join(arms)
            d,f=word.count('h'),word.count('f')
            row=rows[p,d,f]
            row[0]+=1
            ch=10 if d==2 else 5 if f or d==3 else 4
            co=3 if p=='h' else 4
            nodes=[(i,j) for i,w in enumerate(arms) for j in range(len(w))]
            for s,t in walk(combinations(nodes,2)):
                a,b=[arms[i][j] for i,j in (s,t)]
                val=phi(list(between(p,arms,s,t)))
                m=(a!='h')+(b!='h')
                need=co*m+ch*(2-m)
                assert val>=need
                threshold=published[p,d,f][m]
                assert val>=threshold
                tight[p,d,f][m]+=int(val<threshold+1)
                raised[m]+=int(val<need+5)
                row[1]+=1
                row[2+m]=min(row[2+m],val)
                row[5]+=int(val<need+5)
                # Negative control on a direct two-high path before marking.
                if not m and s[0]==t[0] and t[1]-s[1]==2 and arms[s[0]][s[1]+1]=='o':
                    direct+=int(1-(1+1+1)<need)
    assert rows.keys()==published.keys()
    for key,v in sorted(rows.items()):
        assert min(tight[key])>0
        print(*key,*v,'tighter by one than published minima',*tight[key])
    print('control +5 by type',*raised)
    print('totals',*[sum(v[i] for v in rows.values()) for i in (0,1,5)],'unmodified h-o-h direct tests failing',direct)
    assert direct and all(sum(v[i] for v in rows.values())==n for i,n in [(0,243),(1,18874),(5,38)])

def money():
    g,p=39384,56400
    for d,f,c,patterns in [(2,0,10,[(1,1)]),(3,0,5,[(0,2),(1,1)]),(4,0,4,[(0,2),(1,2),(2,1)]),(4,1,5,[(0,2),(1,2),(2,1)])]:
        values=[]
        for r,s in walk(patterns):
            for a in walk(range(min(f,s)+1)):
                fixed=2*p*d+g*(d-1-2)
                high=g*(c*(d-r)-2*(r==2))
                ords=24400*(9-2*f-s+a)-3*g*(s-a)
                fif=-120000*(f-a)+(170000-11*g)*a
                values.append((fixed+high+ords+fif,r,s,a))
        val,*arg=min(values)
        assert val>=640000
        print('oo',d,f,val/10000,'at',arg)
    bound=12*p+13*g+12*24400-max(6*g+120000,14*g-170000)
    print('hh',bound/10000)
    assert bound>=960000
verify()
money()
