"""Three singleton types. Monetary units are millionths."""
import itertools
import sys

order=int(sys.argv[1])
assert order in (-1,1)
# Eight, interior defect, forwards defect, backwards defect.
states=[(0,0,1,1),(0,1,0,1),(0,1,1,0),
        (1,0,0,1),(1,0,1,0),(1,1,0,0)]

def rows(C):
    h=len(C)-4
    for L in itertools.product(states[::order],repeat=4):
        if sum(t[0] for t in L)>3-h or sum(t[1] for t in L)>h-1:
            continue
        r=dict(zip('1234',L))
        for mask in range(1,16)[::order]:
            U=''.join(i for i in '1234' if mask & (1<<(int(i)-1)))
            if any(i not in U and r[i][2]>r[i][3] for i in r):
                continue # only one dummy orientation at a port
            if h==2 and ('1' not in U or len(U)<2):
                continue
            if h==3 and (not set('12')<=set(U) or len(U)<3):
                continue
            yield r,U

def phi(C,r,u,v):
    def arc(s,t):
        L=C+C
        i=L.index(s)
        j=L.index(t,i+1)
        a=b=0
        for z in L[i:j+1]:
            if z.isalpha():
                a+=1
                b+=1
            else:
                e,f,g,h=r[z]
                b+=7+e
                a+=4-(g if z==s else h if z==t else f)
        return a,b
    P,Q=[arc(u,v),arc(v,u)][::order]
    return 1-2*min(P[0],Q[0])+max(P[1],Q[1])

def price(C,r,U,G,edges):
    value=2*(len(C)-4)*5642325+3938400*G
    for i,u in enumerate(C):
        before=C[i-1]+u in edges
        after=u+C[(i+1)%len(C)] in edges
        if u.isalpha():
            value+=1000000*(before+after)
            continue
        e,f,g,h=r[u]
        value+=1492300*(1-e)+108150 if u in U else 2446100*e+9000000*f-123600
        if before or after:
            loss=4-f if u not in U else 4 if before and after else g if before else h
            value+=2000000*loss
    return value

def solve(C,r,U,zero='',target=None):
    H=''.join(i for i in C if i.isalpha())
    T=H+U
    P={(u,v):phi(C,r,u,v) for u,v in itertools.permutations(T,2)
       if (u in zero)==(v in zero)}
    O=sum(-1 if i in U else 1-e-2*f for i,(e,f,g,h) in r.items())
    if len(H)==1:
        pairs=[V for V in ('13','24') if set(V)<=set(U) and V!=zero]
        if len(U)==1:
            pairs=[]
            rules=[(0,0)]
        else:
            rules=list(itertools.product((0,11,12),(0,7,8)))
        edges={'2':['x1','34'],'3':['12','4x']}.get(U,['23'])
        best=-1000
        for x,q in rules[::order]:
            L={(u,v):z-q*sum((u in V)!=(v in V) for V in pairs) for (u,v),z in P.items()}
            D={'x':x}
            for i in '2314':
                if i in U:
                    bound=[L[i,v]-D[v] for v in D if (i,v) in L]
                    D[i]=min(bound+([10] if len(U)>1 else []))
            assert all(D[u]+D[v]<=L[u,v] for u,v in P)
            best=max(best,O+sum(D.values())+q*len(pairs))
        return best,price(C,r,U,best,edges)
    if len(H)==2:
        S=2*int('3' in U)
        D={'x':4,'y':4}
        edges=['23']
        visits='3241'
        L={(u,v):z-S*((u in '13')!=(v in '13')) for (u,v),z in P.items()}
    else:
        s=max(0,-P['x','y'])
        S=-s
        D={'x':0,'y':0,'z':9}
        edges=['34']
        visits='1234'
        L={(u,v):z+(s if set((u,v))==set('xy') else
            -max(0,s-1)*int(target in (u,v))) for (u,v),z in P.items()}
    for i in visits:
        if i in U:
            D[i]=min(L[i,v]-D[v] for v in D)
    assert all(D[u]+D[v]<=L[u,v] for u,v in P)
    G=len(H)-1+O+sum(D.values())+S
    return G,price(C,r,U,G,edges)

out={}
special=0
for C in ['x1234','x1y234','x1z2y34'][::order]:
    for r,U in rows(C):
        Z=['']
        if len(C)==5 and len(U)>=3:
            Z+=[z for z in ('13','24') if set(z)<=set(U)]
        for z in Z[::order]:
            if (z,U) in (('13','123'),('24','234')):
                special+=1
                continue
            for target in ('xy'[::order] if len(C)==7 else [None]):
                G,p=solve(C,r,U,z,target)
                assert p>=64000000,(C,r,U,z,target,G,p)
                out.setdefault((C,len(U),bool(z)),[]).append((G,p))
print('order',order,'tested',sum(map(len,out.values())),'special by hand',special)
for key,V in sorted(out.items()):
    print(key,'count',len(V),'min gain',min(g for g,p in V),'min price',min(p for g,p in V))
control=sum(p<65000000 for V in out.values() for g,p in V)
print('failures removing one unit',control)
assert control>0
