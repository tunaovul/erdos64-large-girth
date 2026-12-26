"""Low thetas and occupied four arms. Independent small word check."""
import itertools
import sys

direction=int(sys.argv[1])
assert direction in (-1,1)
L={'o':4,'f':6,'h':1}
U={'o':7,'f':15,'h':1}

def total(w,c):
    return sum(c[t] for t in w)

def words(pole):
    # Interior U length 3 with two ordinary poles or 4 with two high poles.
    total_u=3 if pole=='o' else 4
    for n in range(1,total_u+1):
        for O in itertools.product('of'[::direction],repeat=n):
            if n+O.count('f')!=total_u:
                continue
            for choose in itertools.product(('','h')[::direction],repeat=n+1):
                if pole=='h' and (choose[0] or choose[-1]):
                    continue
                word=choose[0]+''.join(k+h for k,h in zip(O,choose[1:]))
                if pole=='h' and word.count('h')>1:
                    continue
                yield word

def paths(w,adj,u,v):
    def dfs(i,used,low,high):
        low+=L[w[i]]
        high+=U[w[i]]
        if i==v:
            yield low,high
        else:
            for j in adj[i][::direction]:
                if j not in used:
                    yield from dfs(j,used|{j},low,high)
    return list(dfs(u,{u},0,0))

def inspect(pole,arms):
    w=pole*2+''.join(arms)
    d=w[2:].count('h')
    f=w[2:].count('f')
    adj=[[] for _ in w]
    j=2
    for word in arms:
        arm=[0]+list(range(j,j+len(word)))+[1]
        j+=len(word)
        for a,b in zip(arm,arm[1:]):
            adj[a].append(b)
            adj[b].append(a)
    if pole=='h':
        charge={'h':10,'o':3,'f':3}
    else:
        high=10 if d==2 else 4 if d==4 and f==0 else 5
        charge={'h':high,'o':4,'f':4}
    row=results.setdefault((pole,d,f),[0,0,999,999,999,0])
    row[0]+=1
    for i,j in itertools.combinations(range(2,len(w))[::direction],2):
        P=paths(w,adj,i,j)
        phi=1-2*min(a for a,b in P)+max(b for a,b in P)
        need=charge[w[i]]+charge[w[j]]
        assert phi>=need
        idx=2+int(w[i]!='h')+int(w[j]!='h')
        row[idx]=min(row[idx],phi)
        row[1]+=1
        row[5]+=int(phi<need+5)

results={}
for p in 'oh'[::direction]:
    k=3 if p=='o' else 4
    for A in itertools.combinations_with_replacement(sorted(words(p))[::direction],k):
        d=''.join(A).count('h')
        if d not in ((2,3,4) if p=='o' else (2,)):
            continue
        rings=[p+a+p+b for a,b in itertools.combinations(A,2)]
        if all(total(r,L)>32 and total(r,U)<64 for r in rings):
            inspect(p,A)
print('order',direction)
for key,row in sorted(results.items()):
    print(key,'layouts, pairs, min Phi HH/HO/OO, failures for +5:',*row)
print('total layouts',sum(v[0] for v in results.values()),
      'pairs',sum(v[1] for v in results.values()),
      'control',sum(v[5] for v in results.values()))
assert sum(v[5] for v in results.values())>0
