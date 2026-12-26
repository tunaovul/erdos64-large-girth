"""Extra-arm table and extremal monetary checks in ten-thousandths."""
from itertools import combinations
from sys import argv
d=int(argv[1])
assert d in (-1,1)
G={v:set() for v in 'xyzabcdef'}
for w in ('xazby','xcdy','xefy'):
    for u,v in zip(w,w[1:]):
        G[u].add(v)
        G[v].add(u)
limits={'xy':(10,17),'xz':(6,24),'xa':(5,31),'ya':(10,23),'xc':(5,31),'yc':(9,24),
        'za':(5,31),'zc':(10,38),'ab':(9,30),'ac':(9,38),'ad':(14,45),'cd':(8,31),
        'ce':(9,38),'cf':(13,45)}
def paths(s,t):
    todo=[s]
    while todo:
        w=todo.pop()
        if w[-1]==t:
            h=sum(i in 'xyz' for i in w)
            yield 4*(len(w)-h)+h,7*(len(w)-h)+h
        else:
            todo.extend(w+v for v in sorted(G[w[-1]])[::d] if v not in w)
count=control=0
for u,v in combinations(list(G)[::d],2):
    a,b=zip(*paths(u,v))
    for k in (u+v,v+u):
        if k in limits:
            low,top=limits[k]
            assert min(a)<=low and max(b)>=top
            count+=1
    assert max(b)-min(b)<=37
    for big in 'xy'[::d]:
        need=-2 if {u,v}==set('xy') else sum(10 if x=='z' else int(x==big) if x in 'xy' else 3 if x in 'ab' else 6 for x in (u,v))
        q=1-2*min(a)+max(b)
        assert q>=need
        control+=q<need+1
print('ALL16',count,'bounds, tightened payment failures',control)
assert count==14 and control
p,v,g=56400,93500,39384
P=320000
pure=2*47200+52800+14000*8-5*g
for case,margin in {
    'peel':2*6*p-370000-2*p-max(p,68000+39000),
    'one, tight':676800-134000-160600-p+10000-P,
    'one, parallel':676800-2*160600-p+10000+56000-P,
    'two, ordinary centre':500800-3*p-P,
    'two, high degree 3':500800-P-3*p+P-136000-78000,
    'two, high degree 4':500800-P-4*p+2*(P-136000)-78000,
    'two, higher slope':P-136000-p-v,
    'triangle alternative':14*p+9*17000+20000-3*P,
    'oh':11*p+19600-2*P,
    'pure plus one':pure-94400+34000,
    'four unoccupied R2':55200+259600-445000+74800+56000,
    'four occupied R3 corrected':55200+389400-445000+14000,
    'zero':3*g+3*17000+8*19600-P,
    'one, worst active':2*p+2*g+3*24400+4*19600-P,
    'one, no active alternating':2*p+4*24400+2*14900+4*19600+10000-P,
    'one, insertion':2*p+5*g+2*14900-P
}.items():
    print(case,margin/10000)
    assert margin>=0
