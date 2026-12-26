"""Verify the S assignment for every one-three nine-cycle with a port."""
from itertools import combinations
from collections import Counter


def states():
    for k in range(5):
        for octs in combinations(range(1, 9), k):
            for f in range(9):
                yield octs, f


def run():
    V = range(9)
    T = (0, 4, 8, 3, 7, 2, 6, 1, 5)
    cases = []
    for mask in range(1, 511):
        if mask.bit_count() < 2:
            continue
        ports = [i for i in V if not (mask >> i) & 1]
        runs = []
        for i in ports:
            if (i-1) % 9 not in ports:
                r = []
                while i in ports:
                    r.append(i)
                    i = (i+1) % 9
                runs.append(r)
        k = T.index(ports[0])
        order = T[k:]+T[:k]
        pairs = [((min(i,j),max(i,j)) if i not in ports and j not in ports else None)
                 for i, j in zip(order, order[1:])]
        cases.append((mask, ports, runs, pairs))
    counts=Counter()
    improved=Counter()
    needed=Counter()
    n=0
    mm=[(10**7,None)]*10
    for octs, f in states():
        hi = [3]+[8 if i in octs else 7 for i in range(1, 9)]
        lo = [2]+[3 if i==f else 4 for i in range(1, 9)]
        end = [2]+[4 if i==f or i in octs else 3 for i in range(1, 9)]
        demands = {}
        for i,j in zip(T,T[1:]+(0,)):
            assert (j-i)%9 == 4
            arc = [(i+l)%9 for l in range(1,4)]
            a = end[i]+end[j]+sum(lo[v] for v in arc)
            b = sum(hi)-sum(hi[v] for v in arc)
            w = 2*a-b
            red = 2 if min(i,j) in (1,2,3,4) and abs(i-j)==4 else 0
            demands[min(i,j),max(i,j)] = (w+13,w+13-red)
        for mask, ports, runs, pairs in cases:
            n+=1
            S = 1-(mask>>1).bit_count()+sum(2*lo[i]-hi[i] for i in ports if i)
            d = 54+sum((395 if i==0 else (116 if i in octs else 0)+(464 if i==f else 0)) for i in ports)
            b0, b1 = 0,2
            s=t=0
            for p in pairs:
                if p is None:
                    s=t=0
                else:
                    w,v=demands[p]
                    s=max(0,w-s)
                    t=max(0,v-t)
                    b0+=s
                    b1+=t
            delta=S-1+7*mask.bit_count()-min(b0,b1)
            loss=max(sum(92*lo[i] for i in r) for r in runs)
            price=d+162*delta+loss
            j=mask.bit_count()
            counts[j]+=1
            if b1<b0:
                improved[j]+=1
            if price-162*max(0,b0-b1)<1472:
                needed[j]+=1
            if price<mm[j][0]:
                mm[j]=(price,(ports,octs,f,delta,loss,b0,b1))
            assert price >= 1472
    assert n==734967 and sum(needed.values())>0
    print(n)
    print("g tests reduced_by_split need_split_for_this_rule minimum witness")
    for j in range(2,9):
        print(j,counts[j],improved[j],needed[j],*mm[j])

if __name__=='__main__':
    run()
