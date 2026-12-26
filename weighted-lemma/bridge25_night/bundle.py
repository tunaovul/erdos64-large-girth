"""Two saturated four-arm poles. Import also reruns the theta checks."""
from itertools import combinations, combinations_with_replacement
from collections import defaultdict
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from theta import data, words, fits, d

table = defaultdict(lambda: [0, -999, -999, -999, 0])
for a in combinations_with_replacement(list(words("h","h",4)), 4):
    w = "hh" + "".join(a)
    s = w.count("h") - 2
    if s not in (2,3):
        continue
    if not all(fits("hh"+x+y) for x,y in combinations(a,2)):
        continue
    row = table[s,w.count("f")]
    row[0] += 1
    for i,j,v in data("hh",a):
        if min(i,j) < 2:
            continue
        k = (w[i] != "h") + (w[j] != "h")
        row[k+1] = max(row[k+1], v)
        assert v <= 1-10*(2-k)-3*k
        if v > 1-11*(2-k)-4*k:
            row[4] += 1
print("direction",d)
for key,row in sorted(table.items()):
    print("s,f",*key,"count HH HO OO control-failures",*row)
assert sum(row[4] for row in table.values()) > 0
