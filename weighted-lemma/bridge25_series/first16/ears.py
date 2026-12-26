import networkx as nx
exec(open("work/round2/checkclass.inc").read())
exec(open("work/round2/cost.inc").read())
import sys
from itertools import combinations
from collections import Counter
o=int(sys.argv[1])
def seq(l):return list(l)[::o]
out=Counter()
best={}
for c in seq(range(17,22)):
    W=seq((a,a+d,p) for a in range(c-16) for d in range(9,c-8) for p in range(17-min(d,c-d),min(d,c-d)+1))
    def grow(Q,H,R,sz):
        if Q and not test(Q,H,c,sz):return
        if Q and min(x for x,y,p in Q)==0:
            r=len(Q)+1
            out[c,r]+=1
            cost(Q,H,c)
            if sz<best.get((c,r),(9999,))[0]:best[c,r]=(sz,Q)
        for j,(x,y,p) in enumerate(R):
            if x and not Q and o==1:break
            def check(i,h):
                if i==len(Q):
                    grow(Q+[(x,y,p)],[row+[v] for row,v in zip(H,h)]+[h+[0]],R[j+1:],sz+p-1-max([w for (a,b,q),w in zip(Q,h) if a==x]+[0])-max([w for (a,b,q),w in zip(Q,h) if b==y]+[0]))
                    return
                a,b,q=Q[i]
                if (a,b)==(x,y):return
                d=abs(x-a)+abs(y-b)
                for v in seq([1,2,3] if x==a or y==b else [0]):
                    if not (17<=p+q-2*v+d<=c and 33<=p+q-2*v+c-d<=42):continue
                    if v and any(t and H[i][k] and len({v,t,H[i][k]})!=2 or t and H[i][k] and sorted([v,t,H[i][k]])[0]!=sorted([v,t,H[i][k]])[1] for k,t in enumerate(h)):continue
                    check(i+1,h+[v])
            check(0,[])
    grow([],[],W,c)
assert out[18,2]==2 and best[18,2][0]==25
assert max(low)==5 and all(low[r][0]>384*r for r in low)
assert test([(0,9,8)],[[0]],18,25) and not test([(0,9,7)],[[0]],18,24)
for k in sorted(out):print(k,out[k],best[k][0],best[k][1])
for r in sorted(low):print("cost",r,low[r][0]/(48*r),low[r])
