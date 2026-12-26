"""Extensions at missing high and ordinary incidences, in millionths."""
from pathlib import Path
import itertools, sys
order=int(sys.argv[1])
assert order in (1,-1)
def prelude(file,sentinel):
    return (Path(__file__).resolve().parent/file).read_text().split(sentinel)[0]

duet={}
exec(prelude('degree_duet_check.py','total ='),duet)
count=control=0
for i,j in itertools.product((1,2)[::order],repeat=2):
    for pieces in duet['options'](i,j):
        G={u:set() for u in ''.join(pieces)}
        for part in pieces:
            for u,v in zip(part,part[1:]):
                G[u].add(v)
                G[v].add(u)
        for u,v in itertools.combinations(sorted(set(G)-{'*','X'})[::order],2):
            data=duet['paths'](G,u,v)
            phi=1-2*min(a for a,b in data)+max(b for a,b in data)
            need=(5*sum(z in 'YP' for z in (u,v))+2*(u.islower()+v.islower())
                  if len(pieces)==3 else 6*(u.islower()+v.islower()))
            assert phi>=need
            count+=1
            control+=int(phi<need+2)
print("order",order,"duet tests",count,"control failures",control)
assert control
uncut={}
s=prelude('degree_uncut_check.py','values =').replace('(1,2,3),repeat','(0,1,2,3),repeat')
exec(s.replace('assert min(support)>=0','assert not support or min(support)>=0'),uncut)
summary={}
for row in list(uncut['rows']())[::order]:
    for high in (0,1)[::order]:
        key,price,G=uncut['check'](row,high)
        a=sum(c*(1-b) for b,f,c,g,h in row)
        p=sum((1-c)*b for b,f,c,g,h in row)
        z=sum((1-c)*f for b,f,c,g,h in row)
        L=max(sum(g if c else 4-f for b,f,c,g,h in row[i:i+2]) for i in (0,2))
        beta2=8*G+3*a+5*p+20*z+4*L
        beta1=8*G+2*a+6*p+18*z+2*L
        assert beta1>=32 and beta2>=(48 if key==(0,0) else 64)
        assert price >= (61950000 if key==(0,0) else 64000000)
        summary.setdefault(key,[]).append((price,G,beta2,beta1))
print("uncut total",sum(map(len,summary.values())))
for k in sorted(summary):
    print("uncut",k,"minimum prices, gains, twice half, one",list(map(min,zip(*summary[k]))))
zero=summary[(0,0)]
controls=(sum(p<64000000 for p,g,h,u in zero),sum(h<64 for p,g,h,u in zero),sum(u<33 for p,g,h,u in zero))
print("zero-exit control failures",controls)
assert controls==(2,10,2)
one={}
s=prelude('degree_singleton_check.py','out={}')
s=s.replace('range(1,16)','range(16)').replace('if h==2 and','if False and').replace('if h==3 and','if False and')
s=s.replace("'z':9","'z':charge")
s=s.replace('assert all(D[u]+D[v]<=L[u,v] for u,v in P)','if not all(D[u]+D[v]<=L[u,v] for u,v in P): return -1000,-1000')
exec(s,one)
summary={}
for C in ('x1y234','x1z2y34')[::order]:
    for r,U in one['rows'](C):
        for target in ('xy'[::order] if len(C)==7 else [None]):
            choices=[]
            for charge in range(15)[::order]:
                one['charge']=charge
                G,pr=one['solve'](C,r,U,target=target)
                choices.append((pr,G))
            pr,G=max(choices)
            a=sum(not r[i][0] for i in U)
            p=sum(r[i][0] for i in r if i not in U)
            z=sum(r[i][1] for i in r if i not in U)
            i,j=('23' if len(C)==6 else '34')
            L=(r[i][3] if i in U else 4-r[i][1]) + (r[j][2] if j in U else 4-r[j][1])
            L=max([L]+[4-r[t][1] for t in r if t not in U])
            beta2=8*G+3*a+5*p+20*z+4*L
            beta1=8*G+2*a+6*p+18*z+2*L
            assert pr>=64000000 and G>=4 and beta2>=64 and beta1>40
            summary.setdefault((C,len(U)),[]).append((pr,G,beta2,beta1))
print("singleton total",sum(map(len,summary.values())))
for k in sorted(summary):
    print("single",k,"minimum prices, gains, twice half, one",list(map(min,zip(*summary[k]))))
control=sum(p<65000000 for V in summary.values() for p,*_ in V)
print("singleton control failures",control)
assert control>0
