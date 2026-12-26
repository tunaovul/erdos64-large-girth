"""Physical local checks by clockwise and counterclockwise routes, no source imports.
Use integer millionths. An orientation records which two of circle, cw exit,
ccw exit take the common turn at a cubic. A port records only its active turn.
"""
import sys
from itertools import product,combinations
from collections import defaultdict
sign=int(sys.argv[1])
assert sign in (-1,1)
def rev(xs):return list(xs)[::sign]
I=5642325
g=3938400
W=1000000
def states():
    for r in (7,8):
        for a in (3,4):yield (r,a,0,0)
        same=3 if r==7 else 4
        for pos in range(3):yield (r,)+tuple(7-same if i==pos else same for i in range(3))
def rows(n):
    for t in product(rev(states()),repeat=4):
        if sum(r for r,*_ in t)+n>=32 or sum(a for r,a,*_ in t)+n<=16:continue
        yield dict(zip(rev('1234'),t))
def parts(circle,R):
    H=[x for x in circle if x.isalpha()]
    E={i for i in R if R[i][2]}
    T=H+sorted(E)
    phi={}
    def route(i,j,d):
        u=circle.index(i)
        A=B=0
        while True:
            t=circle[u]
            if t in H: A+=1;B+=1
            else:
                r,a,b,c=R[t]
                B+=r
                if t==i:A+=b if d==1 else c
                elif t==j:A+=c if d==1 else b
                else:A+=a
            if t==j:return A,B
            u=(u+d)%len(circle)
    for i,j in combinations(T,2):
        (a,b),(c,d)=[route(i,j,k) for k in rev([1,-1])]
        phi[i,j]=phi[j,i]=1+max(b,d)-2*min(a,c)
    return H,E,T,phi
def quantities(R,E):
    O=sum(-1 if i in E else 2*a-r for i,(r,a,b,c) in R.items())
    n=sum(R[i][0]==7 for i in E)
    e=sum(R[i][0]==8 for i in R.keys()-E)
    z=sum(R[i][1]==3 for i in R.keys()-E)
    return O,n,e,z
def price16(H,R,E,loss,G):
    _,n,e,z=quantities(R,E)
    return 2*len(H)*I+g*G+2*loss*W+1492300*n+2446100*e+9*W*z+108150*len(E)-123600*(4-len(E))
def init(R,E,loss,G):
    _,n,e,z=quantities(R,E)
    return 8*G+3*n+5*e+20*z+4*loss,8*G+2*n+6*e+18*z+2*loss
def cut(R,E,start,end):
    return (4-R[start][3] if start in E else R[start][1])+(4-R[end][2] if end in E else R[end][1])
# Balanced circle 1,2 from x to y, 3,4 from y to x.
def uncut(R,positive):
    H,E,T,P=parts('x12y34',R)
    O,n,e,z=quantities(R,E)
    s=-P['x','y']
    assert s>=0
    charge={}
    for i in E:
        r,a,b,c=R[i]
        charge[i]=min(6+(r==8 or 2*(a==4)),*(P[i,h]-(h==positive)*max(0,s-1) for h in H))
    pairs={}
    for i,j in combinations(sorted(E),2):
        diff=charge[i]+charge[j]-P[i,j]
        if i+j in ('13','24'): pairs[i+j]=max(0,(diff+1)//2)
        else: assert diff<=0
    # Re-test the actual linear and binary coefficients on every terminal pair.
    L={i:charge[i]-sum(z for k,z in pairs.items() if i in k) for i in E}
    for i,j in combinations(T,2):
        used=sum(L.get(u,0) for u in (i,j))
        used+=sum(z for k,z in pairs.items() if (i in k)!=(j in k))
        if positive in [i,j]:
            used+=-s if i in H and j in H else max(0,s-1)
        assert used<=P[i,j]
    G=1+O-s+sum(L.values())+sum(pairs.values())
    losses=[cut(R,E,i,j) for i,j in ['12','34']]
    price=price16(H,R,E,sum(losses),G)+30900*(16-z-sum(losses))+15450*(sum(r==8 for r,*_ in R.values()))
    # lambda corrections from actual weights, replacing 7 for every cubic,
    # 7 for every port (the common -8 debit) with the actual row.
    return (len(E),len(pairs)),price,G,*init(R,E,max(losses),G)


D=defaultdict(list); old=[];new=[]
for R in rows(2):
    for t in rev('xy'):
        k,*res=uncut(R,t)
        D[k].append(res)
        price,G,half,one=res
        assert price>=(61950000 if not k[0] else 64000000)
        assert one>=32 and half>=(64 if k[0] else 48)
        if any(R[i][2] for i in '12') and any(R[i][2] for i in '34'): old.append(res)
        else:new.append(res)
def show(table):
    for k,row in sorted(table.items()):print(k,len(row),[min(t) for t in zip(*row)])
show(D)
print('uncut totals, old/new',len(old)+len(new),len(old),len(new))
controls=(sum(t[2]<68 for t in old),sum(t[0]<=66000000 for t in old),sum(t[0]<64000000 for t in new),
          sum(t[2]<64 for t in new),sum(t[3]<33 for t in new))
print('uncut controls: old half at 34, old full at 66, new without reserve, new half at 32, new one at 33',controls)
assert len(old)==922 and len(old+new)==1408 and controls[:2]==(4,4) and min(controls)>0

def single(circle,R,target,zero=''):
    H,E,T,P=parts(circle,R)
    O,*_=quantities(R,E)
    t=len(H)
    pairs=[k for k in ('13','24') if set(k)<=E and k!=zero]
    if t==1:
        initial='23'
        ords='2314'
        choices=product([0,11,12],[0,7,8]) if len(E)>1 else [(0,0)]
    elif t==2:
        initial='23'
        ords='3241'
        choices=[(4,2*int('3' in E))]
        pairs=['13']
    else:
        initial='34'
        ords='1234'
        choices=product(rev(range(15)),[0])
    vals={}
    for high,xor in choices:
        s=max(0,-P['x','y']) if t==3 else 0
        linear={i:high if t<3 or i=='z' else 0 for i in H}
        def bound(i,j):
            add=xor*sum((i in pair)!=(j in pair) for pair in pairs)
            if t==3 and target in (i,j):
                add+=-s if {i,j}=={'x','y'} else max(0,s-1)
            return P[i,j]-add
        for i in ords:
            if i not in E:continue
            limits=[bound(i,j)-linear[j] for j in linear if (i in zero)==(j in zero)]
            if t==1 and len(E)>1:limits.append(10)
            linear[i]=min(limits)
        if all(linear[i]+linear[j]<=bound(i,j) for i,j in combinations(T,2) if (i in zero)==(j in zero)):
            vals[high,xor]=t-1+O+sum(linear.values())-s+xor*len(pairs)
    G=max(vals.values())
    L=cut(R,E,*initial)
    # exception: instead cut x1 and 34 or 12 and 4x, all three touched positions ports
    L2=L
    if t==1 and (E=={'2'} or E=={'3'}):
        L2=sum(R[i][1] for i in R.keys()-E)
    est=max([L]+[R[i][1] for i in R.keys()-E])
    extra=W if L2!=L else 0
    def row(gain):
        return (price16(H,R,E,L2,gain)+extra,gain,*init(R,E,est,gain))
    return row(G),row(vals[9,0]) if (9,0) in vals else None

D=defaultdict(list);old=[];new=[];special=0
for circle in rev(['x1234','x1y234','x1z2y34']):
    t=len(circle)-4
    for R in rows(t):
        H,E,T,P=parts(circle,R)
        if t==1 and not E:continue
        zeroes=['']
        if t==1 and len(E)>=3:zeroes.extend(pair for pair in ('13','24') if set(pair)<=E)
        for zero in rev(zeroes):
            if zero and len(E)==3 and (E==set('123') and zero=='13' or E==set('234') and zero=='24'):
                other=(E-set(zero)).pop()
                assert P['x',other]>=6 and P[tuple(zero)]>=2
                special+=1
                continue
            for target in rev('xy' if t==3 else [None]):
                now,fixed=single(circle,R,target,zero)
                if t>1:
                    new.append(now)
                    D[circle,len(E)].append(now)
                    assert now[0]>=64*W and now[1]>=4 and now[2]>=64 and now[3]>40
                needed=t==1 or (len(E)>=t and set('12'[:t-1])<=E)
                if needed:
                    prev=fixed if t==3 else now
                    assert prev and prev[0]>=64*W
                    old.append(prev)
show(D)
print('singletons old, exceptions, revised',len(old),special,len(new))
controls=sum(t[0]<65*W for t in old),sum(t[0]<65*W for t in new)
print('singleton controls',controls)
assert (len(old),special,len(new),controls)==(968,52,1360,(2,6))

# Generate the two wings as choices of the doubled high gap.
# Enumerate paths by BFS of all simple prefixes from each permitted start.
def paths(segments,terminals,shared=False):
    adj=defaultdict(list)
    for seg in segments:
        for u,v in zip(seg,seg[1:]):
            adj[u].append(v);adj[v].append(u)
    for u in rev(sorted(terminals)):
        queue=[u]
        data=defaultdict(list)
        for route in queue:
            v=route[-1]
            if v>u and v in terminals:
                h=sum(t.isupper() for t in route)
                o=len(route)-h
                low=h+4*o-u.islower()-v.islower()
                if shared: low-=int('X*' in route or '*X' in route)
                data[v].append((low,h+7*o))
            for t in rev(adj[v]):
                if t not in route: queue.append(route+t)
        for v in sorted(data):
            uppers=sorted(set(b for a,b in data[v]))
            gap=max([0]+[b-a for a,b in zip(uppers,uppers[1:])])
            yield u,v,1+uppers[-1]-2*min(a for a,b in data[v]),gap
def wing(letter,high):
    for i in rev(range(3)):
        gaps=[1,1,1]
        gaps[i]+=1
        at=0
        chain=''
        for start,n in zip('X'+high,gaps):
            chain+=start+(letter[:3]+'*')[at:at+n];at+=n
        yield i,[chain]
        if i<2:yield i,[chain,('X'+high)[i]+letter[3:]+high[i]]
layouts=cases=violations=marked=control=markedlayouts=big=0
for (i,a),(j,b) in product(wing('abcgh','YZ'),wing('defik','PQ')):
    region=['*X']+a+b
    layouts+=1
    m=len(region)>3
    d='Z' if i==0 else 'Q' if j==0 else 'X'
    markedlayouts+=d=='X'
    for u,v,phi,gap in paths(region,set(''.join(region))-{'*'},True):
        e=int(u.islower())+v.islower()
        need=(2+m)*e+10*(d in (u,v))
        assert gap<=38 and phi>=need
        cases+=1;violations+=phi<need+2
        big=max(big,gap)
        if d=='X' and 'X' not in (u,v):
            need=6*e if m else 2*e+5*((u in 'YP')+(v in 'YP'))
            assert phi>=need
            marked+=1;control+=phi<need+2
print('duet',layouts,cases,violations,big,'marked',markedlayouts,marked,control)
assert (layouts,cases,violations,big,markedlayouts,marked,control)==(25,1851,16,23,9,535,4)

# Full extra-arm surrogate table, use ordinary lower 4 even at exits.
for arms in [2,3]:
    seg=['XaZbY']+['X'+q+'Y' for q in ['cd','ef','mn'][:arms]]
    for u,v,phi,gap in paths(seg,set(''.join(seg))):
        phi-=2*(u.islower()+v.islower())
        for high in 'XY':
            need=lambda x:10 if x=='Z' else 3 if x in 'ab' else 6 if x.islower() else int(x==high)
            assert phi>=(-2 if {u,v}==set('XY') else need(u)+need(v)) and gap<=38
print('extra arms passed')
