"""Independent theta census and numerical contact tests. Run in both directions."""
from itertools import product, combinations, combinations_with_replacement
from collections import Counter
import sys
sgn=int(sys.argv[1])
assert sgn in (-1,1)
def seq(a): return list(a)[::sgn]

# Monetary unit 10^-4
p,v,g=56400,93500,39384
hard=24*4923-120000+6*309
soft=hard+40000+32*4923-2*309
print('f ports',hard,soft,hard-3*g,soft-7*g)
assert min(hard-3*g,soft-7*g)>=-120000
assert soft-4*309-7*g < soft-7*g and hard-3*g < -110000
assert 57*4923-110000-9*g>=-185000
# Words via ordinary subsequences with gaps. Permit a single h as well.
def words(poles):
    for n in seq(range(6)):
        for letters in product(seq("of"),repeat=n):
            if n+letters.count('f')>5: continue
            for bits in product(seq([0,1]),repeat=n+1):
                w=''.join("h"*b+t for b,t in zip(bits,letters+('',)))
                if 'hh' not in poles[0]+w+poles[1]: yield w

def costs(s):
    a,b,c=s.count('o'),s.count('f'),s.count('h')
    return 4*a+6*b+c,7*a+15*b+c
def admiss(s):
    a,b=costs(s)
    return a>=33 and b<=63

def inspect(poles,arms):
    # Private terminals. Paths are a direct same-arm interval, or two
    # terminal pieces meeting at a pole or joined by a free full arm.
    turns=[(i,j) for i,w in enumerate(arms) for j in range(len(w))]
    f=''.join(arms).count('f')
    h=''.join(arms).count('h')
    limits=(10 if poles=='hh' or h==2 else 4 if h==4 and not f else 5,3 if poles=='hh' else 4)
    stats=[999]*3
    fail=0
    for (i,j),(k,l) in combinations(seq(turns),2):
        parts=[]
        if i==k: parts.append(arms[i][min(j,l):max(j,l)+1])
        for r,t in product((0,1),repeat=2):
            if i==k and ((j<l)!=(r==0) or r==t):continue
            start=arms[i][:j+1] if not r else arms[i][j:]
            end=arms[k][:l+1] if not t else arms[k][l:]
            if r==t: parts.append(start+end+poles[r])
            else: parts.extend(start+end+poles+w for u,w in enumerate(arms) if u not in (i,k))
        val=[costs(w) for w in parts]
        phi=1+max(b for a,b in val)-2*min(a for a,b in val)
        cnt=(arms[i][j]!='h')+(arms[k][l]!='h')
        stats[cnt]=min(stats[cnt],phi)
        need=(2-cnt)*limits[0]+cnt*limits[1]
        assert phi>=need
        fail+=phi<need+5
    return len(turns)*(len(turns)-1)//2,fail,stats

N=Counter()
T={}
for poles in seq(('oo','of','ff','fh','oh','hh')):
    # Use every ordered triple passing pair tests, canonicalize to multisets.
    W=list(words(poles))
    nbr={x:{y for y in W if admiss(x+y+poles)} for x in W}
    seen=set()
    values=[]; f_near=[]
    for x in W:
        for y in sorted(nbr[x])[::sgn]:
            for z in sorted(nbr[y]&nbr[x])[::sgn]:
                canon=tuple(sorted([x,y,z]))
                if canon in seen: continue
                seen.add(canon)
                assert '' not in canon
                w=x+y+z
                h=w.count('h')+poles.count('h')
                f=w.count('f')
                N[poles]+=1
                if poles=='hh':
                    if h<=5: assert all(len(u)+u.count('f')-u.count('h')==4 for u in canon)
                    continue
                assert poles in ['oo','fh','oh']
                if poles=='oo' and h<=4:
                    assert h>=2 and (not f or h==4)
                    ct,fail,mins=inspect(poles,canon)
                    row=T.setdefault((poles,h,f),[0,0,0,999,999,999])
                    row[:3]=[row[0]+1,row[1]+ct,row[2]+fail]
                    row[3:]=map(min,row[3:],mins)
                if poles=='oh' and h>=6:
                    values.append((2*h+1)*p)
                    continue
                c=2 if poles=='oh' else 8
                lhs=(2*h+poles.count('h'))*p
                lhs+=g*(4*h-1-poles.count('o'))-185000*poles.count('f')
                lhs+=24400*w.count('o')+f*min(-120000,170000+g*(c-9))
                values.append(lhs)
                if f:f_near.append(values[-1])
    if values:
        print(poles,len(values),min(values),sum(t<650000 for t in values))
        if f_near: print(poles,"interior f contracted",len(f_near),min(f_near),sum(t<650000 for t in f_near))
        assert min(values)>=640000
        if poles=='oo': assert sum(t<650000 for t in values)==10
    if poles=='hh':
        arms=[w for w in W if len(w)-w.count('h')+w.count('f')==4 and w.count('h')<=1]
        for t in combinations_with_replacement(arms,4):
            w=''.join(t)
            if w.count('h')!=2 or not all(admiss(x+y+poles) for x,y in combinations(t,2)): continue
            ct,fail,mins=inspect(poles,t)
            row=T.setdefault((poles,2,w.count('f')),[0,0,0,999,999,999])
            row[:3]=[row[0]+1,row[1]+ct,row[2]+fail]
            row[3:]=map(min,row[3:],mins)
assert N==dict(oo=2429,oh=514,fh=98,hh=664)
print('counts',sorted(N.items()))
for key in sorted(T):print(key,T[key])
assert [sum(row[i] for row in T.values()) for i in range(3)]==[243,18874,38]
# Price after exceptional paths in degree_theta32
for h,f in [(2,0),(3,0),(4,0),(4,1)]:
    c=10 if h==2 else 4 if (h,f)==(4,0) else 5
    cases={2:[(1,1)],3:[(1,1),(0,2)],4:[(2,1),(1,2),(0,2)]}
    val=min(2*p*h+g*(h-3+c*(h-r)-2*(r==2)-3*(s-a)-11*a)
       +170000*a+24400*(9-2*f-s+a)-120000*(f-a)
       for r,s in cases[h] for a in range(1+min(f,s)))
    print('exceptional oo',h,f,val)
    assert val>640000
assert 12*p+13*g+12*24400-max(6*g+120000,14*g-170000)>960000
# Contact estimates in hundredths
def assert_price(x,y): assert x>=y,(x,y)
assert_price(6*1128-2*1606-564+100+560,3200)
assert 6*1128-2*1606-564+100<3200
assert_price(6*1128-1340-1606-564+100,3200)
assert_price(1128*7-2*1732-564,3200)
assert_price(4400-604-564,3200)
assert_price(5008-3*564,3200)
for d in seq(range(2,10)):
    assert_price(5008-d*564-935*max(0,d-4)+1840*(d-2)-780*(d>=3),3200)
assert_price(3068-2*564-1070,560)
# Lower bounds for components, marked triple, with or without short label
assert 1298*4-2*1839+170==1684
for short,other in product(seq([0,1]),repeat=2):
    k=max(4,3+other*2+short)
    assert_price(138*k-5036+1684-371*other-680*short,-3700)
# zero excess adjustment used in fallback, at most one shared incidence
for a,b in product(seq(range(2,10)),repeat=2):
    assert max(0,a+b-5)>=max(0,a-4)+max(0,b-4)
# Exceptional four-label overlays. Collect pair lengths by endpoint matching.
V=range(4)
for l,r in seq([(1,2),(2,1)]):
    u=[5,4,4,3]
    length=lambda a,b:u[a]+u[b]-int({a,b} in ({0,l},{0,r}))
    assert length(0,l)==8 and length(l,3)==7
print('contact tests passed')
