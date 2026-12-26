"""A single noncircular upper class meeting lower components.
Use the two fast.py orders with the corresponding W16 templates.
"""
from runpy import run_path
from math import ceil,floor
import numpy as np
from scipy.optimize import linprog
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from candidates import *
from itertools import combinations,product
from functools import lru_cache


def pieces(blocks):
    for i,g in enumerate(blocks):
        if sum(x['w'] for v,x in g.nodes(data=True))>19:continue
        for h in merges(g):
            sites=[x for x in h if h.degree(x)==2]
            w=nx.get_node_attributes(h,'w')
            a={}; b={}
            for x,y in combinations(sites,2):
                P=[(sum(w[v] for v in u),len(u)) for u in nx.all_simple_paths(h,x,y)]
                a[x,y]=a[y,x]=min(m for m,n in P)
                b[x,y]=b[y,x]=max(4*m-n for m,n in P)
            for x,y in combinations(sites,2):
                m=a[x,y];s=b[x,y]-3*m
                if s<0 or s>12:continue
                opts=[v for v in sites if v not in (x,y)]
                C={v:306 if w[v]==1 else -156 for v in h}
                P={v:632 if w[v]==1 else 122 for v in opts}
                raw=sum(C.values())-1472*(h.size()+1-len(h))
                def cost(t,u):
                    return max(4*(a[u,x]-t),4*(a[u,y]-(m+1-t)))+max(3*t-b[u,x],3*(m+1-t)-b[u,y])
                shifts={u:tuple(cost(t,u) for t in range(1,m+1)) for u in opts}
                req={(u,v):4*a[u,v]-b[u,v]-1 for u,v in combinations(opts,2)}
                yield i,m,s,raw,opts,C,P,shifts,req,h,x,y


def prepare(piece):
    i,m,s,raw,opts,C,P,shifts,req,h,x,y=piece
    w=nx.get_node_attributes(h,'w')
    shift={v:min(q) for v,q in shifts.items()}
    @lru_cache(None)
    def paths(a,b):
        return tuple(set(p) for p in nx.all_simple_paths(h,a,b))
    for u,v in list(req):
        val=1000
        amin=4*min(sum(w[z] for z in q) for q in paths(u,v))
        for t1,t2 in [(x,y),(y,x)]:
            for f,g in product(paths(u,t1),paths(v,t2)):
                if f&g:continue
                bb=3*(17-m)+sum(4*w[z]-1 for z in f|g)
                val=min(val,amin-bb-1)
        assert val<1000
        req[u,v]=min(val,req[u,v])
    runs=[]
    for a in (v for v in h if h.degree(v)==3 or v in (x,y)):
        for b in h[a]:
            j,k=a,b
            run=[]
            while k in opts:
                run.append(k)
                j,k=k,next(z for z in h[k] if z!=j)
            if run and a<k:runs.append(run)
    assert sum(map(len,runs))==len(opts)
    return raw,shift,req,C,P,runs,w


def payment(data):
    raw,shifts,req,C,P,runs,w=data
    # Compute all singleton cut scores, flooring the assignment where possible.
    zero=raw+sum(P[v]-C[v] for v in P)+184*max([0]+[sum(w[v] for v in run) for run in runs])
    need=1
    yield zero
    for Y in range(-7,7):
        y={v:max(-6,t+Y) for v,t in shifts.items()}
        for (u,v),q in req.items():
            t=q-y[u]-y[v]
            if t>0:
                y[u]+=t//2
                y[v]+=t-t//2
        assert all(y[u]+y[v]>=q for (u,v),q in req.items())
        fees={v:P[v]-C[v] for v in y}
        bound=10**10
        # Per-run DP with cap on the longest lost run and count of exits.
        for length in range(max([0]+[sum(w[v] for v in path) for path in runs])+1):
            score={0:raw+184*length}
            for path in runs:
                f={(t,0):a for t,a in score.items()}
                for v in path:
                    g={}
                    for (t,k),a in f.items():
                        j=min(need,t+1),0
                        g[j]=min(g.get(j,10**10),a-162*y[v])
                        if k+w[v]<=length:
                            j=t,k+w[v]
                            g[j]=min(g.get(j,10**10),a+fees[v])
                    f=g
                score={}
                for (t,k),a in f.items():score[t]=min(score.get(t,10**10),a)
            bound=min(bound,score.get(need,10**10))
        yield bound


def make_table(blocks):
    rows=defaultdict(list)
    for piece in pieces(blocks):
        i,m,s=piece[:3]
        rows[m,s].append(tuple(payment(prepare(piece))))
    print("two-exit options",sum(len(z) for z in rows.values()),"pairs",len(rows))
    assert (sum(len(z) for z in rows.values()),len(rows))==(1825,45)
    T=defaultdict(list)
    for (m,s),values in rows.items():
        T[m].append((s,[min(z) for z in zip(*values)]))
    return T


def cuts(g):
    w=nx.get_node_attributes(g,'w')
    rank=g.size()-len(g)+1
    rem=[0,21,30,38,45,51][rank]-sum(w.values())
    cyc=[]
    for c in nx.simple_cycles(g):
        m=sum(w[v] for v in c)
        if m<=21:cyc.append((set(c),63-4*m+len(c),m))
    def paths(t):
        if len(t)>=3 and t[0]<t[-1] and g.degree(t[-1])==2:yield t
        if len(t)<10:
            for v in g[t[-1]]:
                if v not in t:yield from paths(t+[v])
    for u in g:
        if g.degree(u)!=2:continue
        for q in paths([u]):
            interior=[i for i,v in enumerate(q) if g.degree(v)==3]
            if not interior:continue
            for k in (5,9,10):
                if k>5 and len(interior)!=1:continue
                size=sum(w[v] for v in q)
                if size>k:continue
                for e,f in product((1,2),repeat=2):
                    if interior[0]<e or len(q)-1-interior[-1]<f:continue
                    marks=[q[:e]]+[[q[i]] for i in interior]+[q[-f:]]
                    sizes=[sum(w[v] for v in region) for region in marks]
                    if k==5 and max(sizes)>1:continue
                    if k==9 and len(set(sizes))>1:continue
                    if k==10 and sum(sizes)>4:continue
                    def seg(i,j):
                        return sum(w[v] for v in q[q.index(marks[i][0]):q.index(marks[j][-1])+1])
                    holes=[seg(i,i+1)-sizes[i]-sizes[i+1] for i in range(len(marks)-1)]
                    gap=k-size
                    if max(holes)>gap:continue
                    gain=gap-min(holes)
                    if gain>rem:continue
                    extra=[]
                    for c,b,m in cyc:
                        a=set(q)&c
                        if not a:
                            extra.append(0)
                            continue
                        indices=[i for i,x in enumerate(marks) if set(x)&a]
                        if len(indices)<2:break
                        i,j=min(indices),max(indices)
                        d=seg(i,j)
                        if sum(w[x] for x in a)!=d or not set(marks[i])<=a or not set(marks[j])<=a:break
                        delta=k+sizes[i]+sizes[j]-2*d
                        if m+delta<17:break
                        extra.append(max(0,3*delta-sum(w[x]-1 for x in a)))
                    else:
                        if all(b>=t for (_,b,m),t in zip(cyc,extra)):
                            yield tuple(q),k,e,f,gap,gain,tuple(extra)


def choices(g):
    actions=list(cuts(g))
    w=nx.get_node_attributes(g,'w')
    rank=g.size()-len(g)+1
    rem=[0,21,30,38,45,51][rank]-sum(w.values())
    left=tuple(63-4*sum(w[v] for v in t)+len(t) for t in nx.simple_cycles(g) if sum(w[v] for v in t)<=21)
    def rec(cur,used,cost,room,items):
        for i,z in enumerate(items):
            q,k,e,f,h,j,extra=z
            if used.intersection(q) or j>cost or any(a>b for a,b in zip(extra,room)):continue
            yield cur+[z]
            yield from rec(cur+[z],used|set(q),cost-j,tuple(b-a for a,b in zip(extra,room)),items[i+1:])
    yield from rec([],set(),rem,left,actions)


def augment(g,pieces):
    H=g.copy()
    end=max(g)+1
    used=set()
    for q,k,e,f,h,j,extra in pieces:
        for a,b in [(q[0],q[1])] * (e-1)+[(q[-1],q[-2])]*(f-1):
            H=nx.relabel_nodes(H,{b:a})
            H.remove_edges_from(nx.selfloop_edges(H))
            H.nodes[a]["w"]=2
        chain=[q[0],*range(end,end+h),q[-1]]
        if not h and H.has_edge(*chain):return None
        nx.add_path(H,chain)
        for v in range(end,end+h):H.nodes[v]["w"]=1
        end+=h
        used.update(q)
        used.update(chain)
    w=nx.get_node_attributes(H,"w")
    for c in nx.simple_cycles(H):
        m=sum(w[v] for v in c)
        k=1<<(m.bit_length()-1)
        if m<=k or 4*m-len(c)>=4*k:return None
    return H,used&set(H)


def arms(g):
    w=nx.get_node_attributes(g,'w')
    sites,p=allroutes(g)
    y={v:max(p[v,x]//2 for x in sites if v!=x) for v in sites}
    assert all(y[a]+y[b]+1>=z for (a,b),z in p.items())
    assert max(y.values())<=6
    a,b=[v for v in g if g.degree(v)==3]
    paths=[tuple(p[1:-1]) for p in nx.all_simple_paths(g,a,b)]
    assert len(paths)==3
    cap=[63-3*(len(paths[i-1])+len(paths[i-2])+w[a]+w[b])-w[a]-w[b]+2 for i in range(3)]
    def choices(v):
        if w[v]==2:
            yield (0,0,0),(0,0,0),-110
            yield (0,0,0),(1,1,1),-156
        else:
            yield (0,0,0),(0,0,0),306
            for i in range(3):
                yield tuple(int(j!=i) for j in range(3)),tuple(6 if i==j else 9 for j in range(3)),-662
    @lru_cache(None)
    def arm(q):
        def items(t):
            y0=y[t[0]]
            yield 1,0,False,632,False
            yield 1,0,False,306-162*y0,True
            if len(t)>=2:
                y2=min(y0,y[t[1]])
                yield 2,1,False,168,False
                yield 2,1,False,-110-162*(y2+3),True
                yield 2,2,False,122,False
                yield 2,2,False,-156-162*(y2+2),True
                yield 2,9,False,-200,False
                yield 2,9,False,-662-162*(y2-1),True
            if len(t)>=3:
                y3=min(y2,y[t[2]])
                yield 3,6,False,-480,False
                yield 3,6,False,-662-162*(y3-2),True
            for m in range(2,len(t)+1):
                v=max(-7,max(y[u] for u in t[:m]))
                for s,f in T[m]:
                    yield m,s,True,f[0],False
                    yield m,s,True,f[v+8],True
        vals=[{} for v in q]+[{}]
        vals[0][0,0,0,False]=0
        for pos in range(len(q)):
            for m,s,U,cost,active in items(q[pos:]):
                if cost>100000:continue
                for (b,l,h,t),value in vals[pos].items():
                    if b+s>max(cap):continue
                    nxt=0 if active else l+m
                    k=b+s,nxt,max(h,nxt),t or U
                    d=vals[pos+m]
                    d[k]=min(d.get(k,10**9),value+cost)
        best={}
        for (s,l,h,t),c in vals[-1].items():
            best[s,t]=min(best.get((s,t),10**9),c*3+368*h)
        return best
    bound=10**9
    for (a1,a2,c1),(b1,b2,c2) in product(choices(a),choices(b)):
        room=[x-y-z for x,y,z in zip(cap,a2,b2)]
        if min(room)<0:continue
        tabs=[arm(q[i:len(q)-j]) for q,i,j in zip(paths,a1,b1)]
        for (s0,t0),v0 in tabs[0].items():
            if s0>min(room[1],room[2]):continue
            for (s1,t1),v1 in tabs[1].items():
                if s0+s1>room[2]:continue
                for (s2,t2),v2 in tabs[2].items():
                    if not(t0 or t1 or t2):continue
                    if s0+s2>room[1] or s1+s2>room[0]:continue
                    bound=min(bound,v0+v1+v2+3*(c1+c2-2*1472-162))
    return -(-bound//3)


def charge(g,used,orientation=0):
    force=int(not used)
    w=nx.get_node_attributes(g,'w')
    r=g.size()-len(g)+1
    sites,p=allroutes(g)
    y={v:max(p[v,x]//2 for x in sites if v!=x) for v in sites}
    if orientation:
        for v in sorted(sites,key=lambda v:(-y[v],orientation*v)):
            y[v]=max(p[v,x]-y[x]-1 for x in sites if x!=v)
    assert max(y.values())<=6
    assert all(y[a]+y[b]+1>=z for (a,b),z in p.items())
    Cs=[]
    us=[]
    for c in nx.simple_cycles(g):
        m=sum(w[v] for v in c)
        if m<=21:
            Cs.append(set(c))
            us.append((4<<(m.bit_length()-1))-1-4*m+len(c))
    cap=us+[1]*len(g)+[-force]
    base={v:min(306-162*y[v],632) if v in y else 306 if w[v]==1 else -156 for v in g}
    raw=sum(base.values())-(1472)*r-162
    A=[];benef=[]
    def add(s,u,cost,label,is_mix=False):
        if any(x>y for x,y in zip(u,us)):return
        gain=sum(base[v] for v in s)-cost
        if gain<=0 and not is_mix:return
        A.append(u+[int(v in s) for v in g]+[-int(is_mix)])
        benef.append(gain)

    for a,b in g.edges:
        if a not in y or b not in y:continue
        t=min(y[a],y[b])
        if (a in used)!=(b in used):continue
        add([a,b],[int(a in c) for c in Cs],min(168,-110-162*(t+3)),"D7")
        add([a,b],[2*int(a in c) for c in Cs],min(122,-156-162*(t+2)),"D8")
        if a in used:continue
        add([a,b],[9*int(a in c) for c in Cs],min(-200,-662-162*(t-1)),"P")
    for v in g:
        if w[v]!=1:continue
        for a,b in combinations(g[v],2):
            if a not in y or b not in y:continue
            s={a,v,b}
            if s&used:continue
            if v in y:
                add(s,[6*int(v in c) for c in Cs],min(-480,-662-162*(min(y[a],y[v],y[b])-2)),"T")
            else:
                add(s,[0 if v not in c else 6 if s<=c else 9 for c in Cs],-662,"B")
    def paths(p):
        if len(p)>1 and p[0]<p[-1]:yield p
        if len(p)<11:
            for v in g[p[-1]]:
                if v in y and v not in p:yield from paths(p+(v,))
    for v in sites:
        for q in paths((v,)):
            if used.intersection(q):continue
            Y=max(-7,max(y[x] for x in q))
            for s,t in T[len(q)]:
                u=[s*int(v in c) for c in Cs]
                add(q,u,min(t[0],t[Y+8]),f"U{s}",True)
    if force and not any(x[-1] for x in A):return 10**8
    if not A:return raw
    res=linprog(cap,-np.array(A),-np.array(benef),method="highs")
    assert res.success
    # Exact verification of integer-scaled dual variables.
    scale=10**6
    z=[max(0,ceil(scale*t)+1) for t in res.x]
    z[-1]=max(0,floor(scale*res.x[-1])-1)
    assert all(sum(a*t for a,t in zip(row,z))>=scale*gain for row,gain in zip(A,benef))
    return raw-sum(a*t for a,t in zip(cap,z))//scale


if __name__=="__main__":
    order=int(sys.argv[1])
    assert order in (1,-1)
    blocks=run_path("../bridge25_series/double/fast.py")["allG"]
    assert len(blocks)==185
    T=make_table(blocks)
    stats=defaultdict(list)
    for i,g in graphs(f"../bridge25_light/w{order}.txt"):
        r=g.size()-len(g)+1
        if r<2:continue
        for z in [[]]+list(choices(g)):
            if not z and r==2:
                value=arms(g)
            else:
                full=augment(g,z)
                if not full:continue
                h,used=full
                assert h.size()-len(h)+1==r+len(z)
                value=charge(h,used)
                if value<0:
                    value=max(value,charge(h,used,1),charge(h,used,-1))
            assert value>=0,(i,z,value)
            stats[r,len(z)].append(value)
    for key,vals in sorted(stats.items()):
        print("rank, branches",key,"count",len(vals),"least margin",min(vals))
    assert sum(len(v) for v in stats.values())==393
