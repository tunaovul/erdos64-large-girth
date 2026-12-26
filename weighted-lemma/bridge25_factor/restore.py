"""Verify the support restoration criterion for small-cycle generators."""
from pathlib import Path
from ast import literal_eval
from itertools import combinations
from collections import Counter
import networkx as nx


def rank(vectors):
    pivots={}
    for x in vectors:
        while x:
            i=x.bit_length()
            if i in pivots:
                x^=pivots[i]
            else:
                pivots[i]=x
                break
    return len(pivots)


def test(path,cut):
    bad=Counter()
    groups=Counter()
    steps=Counter()
    for line in Path(path).read_text().splitlines():
        r,doubles,edges=literal_eval(line)
        g=nx.Graph(edges)
        small=[]
        for c in nx.simple_cycles(g):
            if len(c)+len(set(c)&set(doubles))<=cut:
                small.append({tuple(sorted((x,c[i-1]))) for i,x in enumerate(c)})
        columns=sorted({sum((tuple(sorted(e)) in c)<<i for i,c in enumerate(small)) for e in edges})
        assert 0 not in columns and rank(columns)==r
        groups[r]+=1
        for t in range(1,r+1):
            for a in combinations(columns,t):
                first=second=0
                for x in a:
                    second|=first&x
                    first|=x
                steps[r]+=1
                if first==second and rank(a)==t:
                    bad[r,t]+=1
    print(path,"types",groups,"families",steps,"failures",bad)


if __name__=='__main__':
    test("u_raw.txt",10)
    test("../bridge25_light/w1.txt",21)
