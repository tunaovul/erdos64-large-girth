"""Reprice the singleton theta turns at the ISLANDS multipliers."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from theta import d, census, data

def evaluate(p, arms):
    a = "".join(arms)
    h = (a+p).count("h")
    if p=="oh" and h>=6:
        return 56400*(2*h+1)
    c=2 if p=="oh" else 8
    s=56400*(2*h+p.count('h'))+39384*(4*h-1)
    s-=39384*p.count('o')+185000*p.count('f')
    s+=24400*a.count('o')+min(-120000,170000+39384*(c-9))*a.count('f')
    return s

print("Order",d)
for p in ("oo","fh","oh")[::d]:
    pp=[evaluate(p,a) for a in census(p)]
    assert min(pp)>=640000
    fails=sum(x<650000 for x in pp)
    if p=="oo":
        assert fails>0
    print(p,len(pp),min(pp),fails)
