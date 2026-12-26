"""Initial price of DEGREE_UNCUT at beta=1/2, no unused high price."""
from pathlib import Path
import sys
namespace = {}
source = (Path(__file__).resolve().parent / "degree_uncut_check.py").read_text()
exec(source.split("\nvalues = {}")[0], namespace)
rows = namespace["rows"]
check = namespace["check"]
order = int(sys.argv[1])
summary = {}
for row in list(rows())[::order]:
    a = sum(c * (1-b) for b,f,c,g,h in row)
    p = sum((1-c)*b for b,f,c,g,h in row)
    z = sum((1-c)*f for b,f,c,g,h in row)
    L = max(sum(g if c else 4-f for b,f,c,g,h in row[i:i+2]) for i in (0,2))
    for high in (0,1)[::order]:
        key,_,gain = check(row,high)
        twice = 8*gain + 3*a + 5*p + 20*z + 4*L
        summary.setdefault(key,[]).append(twice)
        assert twice >= 64
total = sum(map(len,summary.values()))
control = sum(v<68 for r in summary.values() for v in r)
print("order",order,"tests",total)
for key,values in sorted(summary.items()):
    print(key,"minimum",min(values)/2)
print("failures at price 34",control)
assert total==922 and control>0
