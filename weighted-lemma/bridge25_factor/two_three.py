"""Check all placements on the nine-cycle with a fifteen and two threes.

The second run reverses the vertex list, mask order and greedy tie order.
The proof in TWOTHREE.md uses the resulting explicit feasible incidences.
"""
from itertools import combinations
from collections import Counter


def placements(reverse):
    vs = list(range(8, -1, -1) if reverse else range(9))
    for light in combinations([i for i in vs if i], 2):
        for soft in vs:
            if soft in light:
                continue
            rows = [15] + [3 if i in light else 7 for i in range(1, 9)]
            lower = [6] + [2 if i in light else 3 if i == soft else 4 for i in range(1, 9)]
            yield rows, lower, soft


def demands(rows, lower):
    inside = {}
    for i in range(9):
        for j in range(9):
            inside[i, j] = tuple((i+t) % 9 for t in range(1, (j-i) % 9))

    def cost(i, j):
        arcs = (inside[i, j], inside[j, i])
        ends = sum({3: 2, 7: 4, 15: 6}[rows[x]] for x in (i, j))
        low = min(sum(lower[x] for x in arc) for arc in arcs)
        top = max(sum(rows[x] for x in arc) for arc in arcs)
        return ends + 2*low - (rows[i]+rows[j])//2 - top

    return {(i, j): cost(i, j) for i in range(9) for j in range(9) if i != j}


def lost(rows, lower, exits):
    result = 54
    for i in range(9):
        if i in exits:
            result += 790 * (rows[i] == 15)
        elif rows[i] == 3:
            result += 395
        elif rows[i] == 7 and lower[i] == 3:
            result += 464
    longest = 0
    for i in range(9):
        run = 0
        while i not in exits:
            run += lower[i]
            i = (i+1) % 9
        longest = max(longest, run)
    return result + 92*longest


def check(reverse):
    counts = Counter()
    minima = {}
    failures = Counter()
    controls = 0
    for rows, lower, soft in placements(reverse):
        w = demands(rows, lower)
        base = 4 - 2*bool(soft)
        for mask in (range(511, 0, -1) if reverse else range(1, 512)):
            g = mask.bit_count()
            if g < 2:
                continue
            counts[g] += 1
            exits = [i for i in range(9) if mask >> i & 1]
            pairs = list(combinations(exits, 2))
            paid = lost(rows, lower, exits)
            z = {i: (1+max(w[i, j] for j in exits if i != j))//2 for i in exits}
            for i in sorted(exits, key=lambda i: (-z[i], -i if reverse else i)):
                z[i] = max(w[i, j]-z[j] for j in exits if j != i)
            assert all(z[i]+z[j] >= w[i, j] for i, j in pairs)
            total = paid + 162*(base-sum(z.values()))
            if total < 1472:
                failures[total] += 1
                assert total in (1114, 1325, 1438)
                assert g in (4, 6) and set(exits) <= {1, 2, 3, 6, 7, 8}
                assert sum(i <= 3 for i in exits) == g//2
                assert all(w[i, j] <= (0 if j == i+5 else -2) for i, j in pairs)
                # In the integer assignment use a single contracted vertex.
                offset2 = {i: -1 if i <= 3 else 1 for i in exits}
                assert all(offset2[i]+offset2[j] >= 2*w[i, j] for i, j in pairs)
                if total < 1438:
                    join = 2 if g == 4 and total == 1114 else 1
                    z = {i: -join if i <= 3 else 0 for i in exits}
                    if join == 2:
                        z = dict.fromkeys(exits, -1)
                        assert exits == [1, 3, 6, 8]
                        assert (rows.index(3), max(i for i in exits if rows[i] == 3), soft) in (
                            (1, 6, 3), (3, 8, 6))
                        assert rows.count(3) == 2 and all(rows[i] == 7 for i in (2, 4, 5, 7))
                        controls += 1
                    for i, j in pairs:
                        assert z[i]+z[j]+join*(j == i+5) >= w[i, j]
                    total = paid + 162*(base-sum(z.values())-join)
                total += 24*(base+g//2)
            assert total >= 1472
            minima[g] = min(minima.get(g, total), total)
    assert sum(counts.values()) == 98392 and controls == 2
    return sorted(counts.items()), sorted(failures.items()), sorted(minima.items())


if __name__ == "__main__":
    forward = check(False)
    backward = check(True)
    assert forward == backward
    print("Forward and reverse agree on counts, failed initial rule and final minimum")
    for field in forward:
        print(field)
