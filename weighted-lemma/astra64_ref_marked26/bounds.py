"""Rational and integer checks on the proof inequalities. No imports from given."""
import sys
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
sign=int(sys.argv[1])
assert sign in (1,-1)
def rev(iterable): return list(iterable)[::sign]
def up(x): return -(-x.numerator//x.denominator)
c={65536:F(4,65536)}
for i in range(15,5,-1):
    k=1<<i
    c[k]=(2+(k-F(1,2))*c[k*2])/(k+F(1,2))
assert 32*c[64]<F('1.9691')
print('c64',c[64],float(32*c[64]))
for k in rev(c):
    assert c[k]*k>=F('3.938') and c[k]*(k+1)>=F('3.9997')
    assert c[k]*(3*F(k+1,2)-6)>5
    for r,h in [(1,1),(2,2),(3,1),(4,0)]:
        M=k+1 if r==1 else (k+F(1,2))*(r+F(h,3))/2
        assert 32*(M*c[k]-r)>=F('95.99')
print('smallest terminal one-cycle gain',min(float(32*((k+1)*v-1)) for k,v in c.items()))
assert 32*(65*c[64]-1)<96

# price units 10^-6
I=5642325
g=3938400
W=10**6
def gain(k,m): return 2*k+2*m-2+(m+1)//2
def loss(k,m): return F((k-1)*(8*k-3*m-2),k)
table=[]
for k in rev(range(3,21)):
    for m in rev(range(max(0,k-3),2*k+1)):
        G=gain(k,m)
        residual=2*k*I+g*G-32000000*k
        if m:
            residual+=1492300*(m-1)+2*W*(8*k-3*m-2)+108150*m-123600*(2*k-m)
            assert residual>=2912900
        else:
            residual+=16*k*W-247200*k
            assert residual==865950
        initial=8*G+2*loss(k,m) if m else 8*G+32
        assert initial>=32*(k-1)
        if G<=12:
            sh=max(0,32*(k-1)-4*G-2*loss(k,m)-F(3,2)*max(0,m-1))
            table.append((k,m,G,up(100*sh)))
        if k==3 and m<=1:
            assert 64-4*G-2*(14-3*m)<=20
print('small h, hundredths',sorted(table))
assert sorted(table)==[(3,0,4,1867),(3,1,7,1067),(3,2,9,517),(3,3,12,0),(4,1,9,1950),(4,2,11,1450)]
# also allow zero-exit pair, budget marks and gain
classes=table+[(2,0,2,800)]
for h in rev(range(2,6)):
    cap=(77+9*h)//8-3
    allowed=[]
    for r in range(4):
        for bundles in combinations_with_replacement(classes,r):
            if sum(max(0,k-m) for k,m,G,s in bundles)>3 or sum(G for k,m,G,s in bundles)>cap:continue
            if h==2 and len(bundles)>1:continue
            allowed.append((sum(s for k,m,G,s in bundles),bundles))
    print(h,'cap',cap,'maximum',max(allowed))
    if h>=3:
        assert max(allowed)[0]<-7150+2250*h+{3:2700,4:2300,5:0}[h]
assert 8*gain(3,0)<64
for k in rev(range(2,21)):
    for m in rev(range(2*k+1)):
        G=2*k+4*m+6
        assert (2*k+4)*I+g*G+2*W*(8*k-3*m-1)-123600*(2*k+2)>32*(k+1)*W
        if k-m<=3:
            G+=3*max(0,k-1-m)
            assert G>12 and G>=4*k
for m in range(3):
    assert 2*I+g*(2+m)+2*W*(8-3*m)-123600*(2-m)+1492300*m>32*W
assert 11*I+18*g>128*W
# 4-unit private links without f: place high vertices at internal gaps.
# vertices: 0 hard port seven, 1 port eight, 2 cubic seven, 3 cubic eight.
# Allow soft ports by their >=9 direct contribution; no bonus needed here.
def links():
    for w in product(rev(range(4)),repeat=4):
        for bits in product(rev([0,1]),repeat=3):
            cuts=[0]+[j+1 for j,b in enumerate(bits) if b]+[4]
            r=sum(bits)
            bad=sum(max(w[i:j])<2 for i,j in zip(cuts,cuts[1:]))
            for lossrate,extra in [(F(196*2,3),130),(147,140),(196,195)]:
                premium=extra if r<=1 and (extra!=195 or not r) else 0
                # Ignore favourable simultaneous losses except at neighboring ports.
                drop=max(4 if min(w)<2 else int(premium>0 or 2 in w),
                         8 if any(not bits[i] and max(w[i:i+2])<2 for i in range(3)) else 0)
                shortage=w.count(0)*170+premium-244*w.count(1)-lossrate*drop
                assert shortage<=160*int(bool(bad))
                yield shortage
u=list(links())
print('link checks',len(u),'worst shortfall in hundredths',max(u))
assert max(u)>150
# Complete branch terms and h=2 slack. Check known necessary boundaries.
assert -715+450+270==5
assert -715+450+75+340>140
assert -715+450+680>200
assert -715+675+230>180
assert -715+1125>195
assert -445+225+340>0
assert 95990000-69902250-12000000>0
assert 205+6*160<1200
for d in rev(range(3,21)):
    pay=15*d*W-33*W-9*492300+15450+15*W*(d==3)
    assert pay>=max(4,d)*I+9350000*max(0,d-4)
print('bounds passed')
