"""Independent reverse-order test for the one-three nine-cycle with ports.

Use a maximum-weight matching on the distance-four paths. The matching
recurrence computes the same sum as the incidence construction in one_nine.py
by differencing consecutive optimum values.
"""
from itertools import product, combinations


def check():
    vertices = range(9)
    # The lists are indexed by cyclic position, starting at the three.
    layouts = []
    for roles in product([False, True], repeat=9):
        g = sum(roles)
        if not 2 <= g < 9:
            continue
        root = roles.index(False)
        seq = [ (root - 4*j) % 9 for j in range(1,9) ]
        dp_edges = [(a,b) if roles[a] and roles[b] else None
                    for a,b in zip(seq,seq[1:])]
        runs = []
        for e in vertices:
            if not roles[e] or roles[e-1]:
                continue
            run = []
            k = (e-1)%9
            while not roles[k]:
                run.append(k)
                k = (k-1)%9
            runs.append(run)
        layouts.append((roles,g,dp_edges,runs))
    counts = [[0,0,0,10**6] for j in range(9)]
    for rows in product((8,7),repeat=8):
        if sum(rows)>60:
            continue
        row = (3,)+rows
        for soft in reversed(range(9)):
            active = [2] + [3 if t==soft else 4 for t in range(1,9)]
            endpoint = [2]+[3 if active[t]==4 and row[t]==7 else 4
                          for t in range(1,9)]
            values = {}
            for a in vertices:
                b = (a-4)%9
                short = [(a-j)%9 for j in range(1,4)]
                long = [(a+j)%9 for j in range(6)]
                req = 2*(endpoint[a]+endpoint[b]+sum(active[j] for j in short))
                req -= sum(row[j] for j in long)
                values[a,b] = req+13, int(0 not in short and a and b != 0)*2
            for roles,g,path,runs in layouts:
                price = -162 + 1134*g
                for j in vertices:
                    if roles[j]:
                        price += 162*(1 if j==0 else -1)+6
                    else:
                        price += 162*(2*active[j]-row[j])
                        price += {3:{2:401},7:{3:470,4:6},8:{3:586,4:122}}[row[j]][active[j]]
                price += 92*max(sum(active[j] for j in run) for run in runs)
                t=u=x=y=0
                for e in path:
                    w,c = values[e] if e else (0,0)
                    t,u=u,max(u,t+w)
                    x,y=y,max(y,x+w-c)
                best = price-162*min(u,y+2)
                assert best>=1472
                cnt = counts[g]
                cnt[0]+=1
                cnt[1]+=int(u>y+2)
                cnt[2]+=int(price-162*u<1472)
                cnt[3]=min(cnt[3], best)
    print(sum(row[0] for row in counts))
    print("g tests reduced_by_split need_split_for_this_rule minimum")
    for j in range(2,9):
        print(j,*counts[j])


if __name__ == "__main__":
    check()
