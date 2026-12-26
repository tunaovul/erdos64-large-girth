"""Exact local checks for EXITS.md. Run with python3 -IB exits.py."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from pathlib import Path
import runpy
import sys
import networkx as nx


def check(order):
    src = Path(__file__).resolve().parent.parent / 'astra64_close_V/round1/clusters.py'
    sys.argv = [str(src), '5', '10', str(order)]
    with redirect_stdout(StringIO()):
        data = runpy.run_path(str(src))
    assert data['exceptions'] == 0 and data['tot'] == 46
    turn_types, records = set(), Counter()
    for batch in data['seen'].values():
        for graph in batch:
            s = len(graph)
            a = graph.size() - s + 1
            X = sorted((v for v in graph if graph.degree(v) == 2), reverse=order != 1)
            assert len(X) == s - 2*a + 2
            pairs = {}
            for x,y in combinations(X, 2):
                P = sorted({1+d for d in data['paths'](graph, x, y)})
                assert P[0] <= 10
                assert all(j-i <= 8 for i,j in zip(P, P[1:]))
                pairs[x,y] = P[0], P[-1]-P[0]
            small = [e for e,(m,g) in pairs.items() if 3*g < m]
            radius = {x:(1 if s in (9,10) else 2) for x in X}
            if s == 11:
                assert len(small) == 1 and pairs[small[0]] == (5,1)
                radius[small[0][0]] = 1
            elif s not in (9,10,17,18,19):
                assert not small
            threshold = 7 if s == 5 else 5 if s in (9,10) else 10
            related = set()
            for (x,y),(m,g) in pairs.items():
                t = radius[x]+radius[y]+1
                r = 3*g-m >= threshold
                if r:
                    related.add(frozenset((x,y)))
                z = 3*g-m-t
                assert m+t <= 15 and z >= (-9 if not r else 2)
                if r and z <= 4:
                    assert (m,g,t) in [(2,3,5),(4,3,3)]
                if z <= -7:
                    assert (m,g,t) in [(6,0,3),(9,2,5),(10,2,5)]
                turn_types.add((m,g,t,r))
            # Every triple contains a related pair.
            if order == 1:
                assert all(any(frozenset(e) in related for e in combinations(Y,2))
                           for Y in combinations(X,3))
            else:
                F = nx.Graph()
                F.add_nodes_from(X)
                F.add_edges_from(tuple(e) for e in related)
                assert max(map(len,nx.find_cliques(nx.complement(F)))) <= 2

            if s in (5,11,15):
                if order == 1:
                    pent = set().union(*(set(C) for C in nx.simple_cycles(graph,length_bound=5)))
                else:
                    pent = set().union(*(set(Y) for Y in combinations(graph,5)
                                         if graph.subgraph(Y).size() == 5))
                bound = {5:0, 11:2, 15:3}[s]
                for Y in combinations(set(X)-pent,bound+1):
                    assert any(nx.shortest_path_length(graph,x,y) <= 2 for x,y in combinations(Y,2))
            else:
                bound = s//3
            A = len(X)-bound-2
            if s == 9:
                ordinary = 2
            elif s == 10:
                ordinary = 2*A-8
            elif s in (17,18,19):
                ordinary = 3*A-8
            else:
                ordinary = 4*A-7-(3 if s==11 else 0)
            assert s + ordinary >= 10*a
            records[(s,a,bound,ordinary)] += 1
    return records, turn_types


if __name__ == '__main__':
    R,T = check(1)
    assert (R,T) == check(2)
    assert (2,3,5,True) in T and (6,0,3,False) in T
    assert R[(5,1,0,5)] == 1 and R[(11,2,2,10)] == 1
    print('order rank port_bound ordinary_bound types')
    for row,k in sorted(R.items()):
        print(*row,k)
    print('both orders',sum(R.values()),'graphs',len(T),'turn types')
