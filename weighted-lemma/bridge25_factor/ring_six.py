"""Six-vertex isolated circles with three threes and three doubles."""
from itertools import product,combinations,permutations
import sys
from collections import Counter



def exact(state):
    n=len(state)
    b,a,L,R=zip(*state)
    p={}
    for i,j in combinations(range(n),2):
        left=[(R[i]+L[j]+sum(a[i+1:j]),b[i]+b[j]+sum(b[i+1:j])),
              (L[i]+R[j]+sum(a[:i]+a[j+1:]),b[i]+b[j]+sum(b[:i]+b[j+1:]))]
        p[i,j]=p[j,i]=2*min(x for x,y in left)-max(y for x,y in left)
    return p


def pay(state,mask,p):
    n=len(state)
    b,a,L,R=zip(*state)
    I=tuple(i for i in range(n) if mask>>i&1)
    J=tuple(i for i in range(n) if not mask>>i&1)
    cost=sum((6 if i in I else 401 if b[i]==3 else (6 if b[i]==7 else 122)+464*(a[i]==3)) for i in range(n))
    score=sum((1 if b[i]==3 else -1) if i in I else 2*a[i]-b[i] for i in range(n))
    score2=2*score+sum(1 if b[i]!=8 else -1 for i in I)
    longest=r=0
    for t in range(2*n):
        i=t%n
        r=0 if i in I else r+a[i]
        longest=max(longest,r)
    paid=cost+92*longest
    if paid>=1472:return paid
    gains=[0,0]
    for d in (0,1):
        if d and len(I)<4:continue
        q={(i,j):p[i,j]-1+d for i in I for j in I if i!=j}
        for order in permutations(I):
            y={i:max((q[i,j]+1)//2 for j in I if j!=i) for i in I}
            for i in order:
                y[i]=max(q[i,j]-y[j] for j in I if j!=i)
            assert all(y[i]+y[j]>=q[i,j] for i,j in q)
            u=2*(1+sum(y.values()))-d*len(I)
            gains[d]=max(gains[d],(score2 if d else 2*score)-u)
            if paid+81*gains[0]+12*gains[1]>=1472:return paid+81*gains[0]+12*gains[1]
    return saving(I,p,score,score2,gains,paid,state)

def splits(state,I,p):
    b,a,L,R=zip(*state)
    n=len(state)
    def arc(i,j):
        path=[(i+t)%n for t in range(1,(j-i)%n)]
        return R[i]+L[j]+sum(a[t] for t in path),b[i]+b[j]+sum(b[t] for t in path)
    def data(i,j):
        x,y=arc(i,j)
        t,u=arc(j,i)
        assert p[i,j]==2*min(x,t)-max(y,u)
        return min(x,t),max(y,u)
    def add(x,y):return x[0]+y[0],x[1]+y[1]
    def cut(s,other,within,prior,after):
        l=prior[0]-after[0]
        g=prior[1]-after[1]
        c=max(0,min(20,2*l-2,max(65-g,2*l-40))) if g<=64 else 0
        return max(s-3-c,min(s-3,other,within+20))
    for length in (3,2,1):
        for start in range(n):
            order=tuple((i+start)%n for i in range(n))
            H=tuple(i for i in order[:length] if i in I)
            K=tuple(i for i in order[length:] if i in I)
            if not H or not K:continue
            Q={}
            for i,j in combinations(H,2):
                for k,m in combinations(K,2):
                    S=p[i,k]+p[j,m]
                    T=p[i,m]+p[j,k]
                    D=p[i,j]+p[k,m]
                    fore=add(arc(i,j),arc(k,m))
                    back=add(arc(j,k),arc(m,i))
                    either=min(fore[0],back[0]),max(fore[1],back[1])
                    Q[i,j,k,m]=max(cut(S,T,D,add(data(i,k),data(j,m)),either),
                                   cut(T,S,D,add(data(i,m),data(j,k)),fore))
            yield H,K,Q


def saving(I,p,score,score2,gains,paid,state):
    for H,K,Q in splits(state,I,p):
        for J in (7,9,6,8,5,4,3,2,1,10,11):
            for d in (0,1):
                if d and len(I)<4:continue
                W={(i,j):p[i,j]-1+d-J*((i in H)!=(j in H)) for i,j in combinations(I,2)}
                W.update({index:q-2+2*d for index,q in Q.items()})
                values={i:max(-((-z)//len(t)) for t,z in W.items() if i in t) for i in I}
                for order in (H+K,K+H,tuple(reversed(H+K)),tuple(reversed(K+H))):
                    y=values.copy()
                    for i in order:
                        y[i]=max(z-sum(y[j] for j in t if j!=i) for t,z in W.items() if i in t)
                    assert all(sum(y[j] for j in t)>=z for t,z in W.items())
                    u=2*(1+J+sum(y.values()))-d*len(I)
                    gains[d]=max(gains[d],(score2 if d else 2*score)-u)
                    if paid+81*gains[0]+12*gains[1]>=1472:return paid+81*gains[0]+12*gains[1]
    return paid+81*gains[0]+12*gains[1]


def main():
    h=[(7,4,3,3),(7,3,4,3),(7,3,3,4),(8,4,3,4),(8,4,4,3),(8,3,4,4)]
    direction=int(sys.argv[1])
    assert direction in (1,-1)
    for word in ["111222","112122","121212"][::direction]:
        word=word[::direction]
        stats=Counter()
        margin=10000
        for D in product(h[::direction],repeat=3):
            if sum(x[1]==3 for x in D)>1 or sum(x[0]==8 for x in D)>1:continue
            it=iter(D)
            state=tuple(next(it) if a=="2" else (3,2,2,2) for a in word)
            p=exact(state)
            for mask in range(64)[::direction]:
                if mask.bit_count()<2:continue
                got=pay(state,mask,p)
                stats[mask.bit_count()]+=1
                assert got>=1472,(word,got,mask,state)
                margin=min(margin,got-1472)
        assert sum(stats.values())==2280
        print(word,stats,"margin",margin)


if __name__=="__main__":
    main()
