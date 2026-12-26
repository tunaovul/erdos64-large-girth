"""Contact test for the two-three slice.

Use only Python integers and the networkx graph constructors in overlap.py.
The reverse test changes the order of routes and the incidence tie break.
"""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import sys
import networkx as nx
sys.path.insert(0, str(Path(__file__).resolve().parent))
from overlap import unique


def pair_data(g, sites, hard_pent):
    r = nx.get_node_attributes(g, "r")
    cap = {v: {3:2, 7:4, 15:6}[r[v]] for v in g}
    neighbours = {v: list(g[v]) for v in g}
    result = {}
    gap = extra = 0
    for ix, a in enumerate(sites):
        # All simple routes from a to the later exits. Saturate all heavy
        # lower endpoints first, then decrease at fifteen endpoints.
        to = {v: [] for v in sites[ix+1:]}
        def visit(v, used, low, high):
            if v in to:
                end_cut = 2*((r[a]==15)+(r[v]==15))
                to[v].append((low-end_cut, high))
            for w in neighbours[v]:
                if not (used >> w) & 1:
                    visit(w, used | (1<<w), low+cap[w], high+r[w])
        visit(a, 1<<a, cap[a], r[a])
        for b, pairs in to.items():
            tops = sorted(x[1] for x in pairs)
            for x, y in zip(tops, tops[1:]):
                gap = max(gap, y-x)
            w = 2*min(x[0] for x in pairs)-tops[-1]
            if hard_pent:
                h = (r[a]==7)+(r[b]==7)
                w -= max(0, 2*h-1)
            result[a,b] = result[b,a] = w
    return result, gap


def signed(g, name, reverse):
    row = nx.get_node_attributes(g, "r")
    sites = sorted((v for v in g if g.degree(v)==2), reverse=reverse)
    branch = [v for v in g if g.degree(v)==3]
    assert len(sites)+len(branch)==len(g)
    rank = len(branch)//2+1
    assert rank==g.number_of_edges()-len(g)+1
    p,gap = pair_data(g, sites, name=="PIT")
    assert gap<=57
    top = max(p.values())
    # All values include the local d and the S contribution, in DENSITY
    # units. At a retained exit the incidence y+1/2 subtracts 162*y.
    cubic = {3:168, 7:-156, 15:-662}
    port = {3:563, 7:122, 15:-480}
    mass = {3:184, 7:368, 15:552}
    base = -162 - 1472*rank + sum(cubic[row[v]] for v in branch)
    if top<=-16:
        y = top//2
        assert 2*y+1>=top
        default = base + sum(port[row[v]] for v in sites)
        add = sorted(cubic[row[v]]-162*y-port[row[v]] for v in sites)
        assert min(add)>0
        cost = min(default+sum(add[:2])+184,default+sum(add))
        assert cost>=0
        return rank, gap, top, cost
    assert rank==2
    assert name in {"PIT","adjT_adjT","adjT_T","adjT_J","T_T"}
    # A theta. Find one set of exterior incidences for every possible exit.
    y = {v:max(p[v,j]//2 for j in sites if j!=v) for v in sites}
    for v in sorted(sites, key=lambda v:-y[v]):
        y[v] = max(p[v,j]-y[j]-1 for j in sites if j!=v)
    assert all(y[v]+y[u]+1>=p[v,u] for v,u in combinations(sites,2))
    # Compare even port/exit masks not occurring in the instance. Count the
    # maximum run of ports in each arm, truncated number of exits, cost.
    values = []
    for path in nx.all_simple_paths(g,*branch):
        arm = path[1:-1]
        table = {}
        for mask in range(1<<len(arm)):
            cost = best = run = 0
            for i,v in enumerate(arm):
                if mask>>i&1:
                    run = 0
                    cost += cubic[row[v]]-162*y[v]
                else:
                    run += mass[row[v]]
                    best = max(best,run)
                    cost += port[row[v]]
            key = (best,min(2,mask.bit_count()))
            table[key] = min(table.get(key,10**9),cost)
        values.append([(k,t,c) for (k,t),c in table.items()])
    assert len(values)==3
    answer = 10**9
    for triple in product(*values):
        if sum(t for k,t,c in triple)<2:
            continue
        loss = sum(k for k,t,c in triple)-min(k for k,t,c in triple)
        answer = min(answer, base+loss+sum(c for k,t,c in triple))
    assert answer>=0, (name,answer,sites,row,y)
    return rank,gap,top,answer


def run(reverse):
    cases = defaultdict(list)
    for name,g in unique():
        if reverse:
            g=nx.convert_node_labels_to_integers(g, ordering="decreasing degree")
        cases[name].append(signed(g,name,reverse))
    print("reverse",int(reverse))
    print("type count rank step demand margin")
    for name in sorted(cases):
        items=cases[name]
        print(name,len(items),max(t[0] for t in items),max(t[1] for t in items),
              max(t[2] for t in items),min(t[3] for t in items))
    print("total",sum(len(s) for s in cases.values()))


if __name__=="__main__":
    run(False)
    run(True)
