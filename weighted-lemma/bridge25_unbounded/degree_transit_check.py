"""Finite path arithmetic for DEGREE_EXTEND, with optimistic endpoint data."""
import itertools
import sys


def check(sign):
    def directions(values):
        return list(values)[::sign]

    def bounds(arms, parts):
        result = {}
        graph = {}
        for arm in directions(arms):
            for v in arm:
                graph.setdefault(v, [])
            for a, b in zip(arm, arm[1:]):
                graph[a].append(b)
                graph[b].append(a)

        def all_paths(source, target, so_far=""):
            new = so_far + source
            if source == target:
                yield new
            else:
                for v in directions(graph[source]):
                    if v not in new:
                        yield from all_paths(v, target, new)

        def scalar(path, ordinary):
            return sum(1 if v in 'xyz' else ordinary for v in path)

        for i, j in directions(itertools.combinations_with_replacement(range(len(parts)), 2)):
            for a, b in directions(itertools.product(parts[i], parts[j])):
                if a == b:
                    continue
                paths = list(all_paths(a, b))
                low = min(scalar(p, 4) for p in paths)
                top = max(scalar(p, 7) for p in paths)
                price = 1 - 2 * low + top
                result[i, j] = min(result.get((i, j), 100), price)
        return result

    hh = bounds(['x12y', 'x34y', 'xabcdefy'], ['xy', '1234', 'abcdef'])
    ll = {}
    for i, other in directions(itertools.product(range(6), ['aydb', 'adyb'])):
        arm = 'a' + '12345'[:i] + 'z' + '12345'[i:] + 'b'
        data = bounds(['axcb', other, arm], ['xy', 'cd', 'z', '15', '234'])
        for key, price in data.items():
            ll[key] = min(ll.get(key, 100), price)
    print('direction', sign)
    controls = []
    for name, table, assigned in [('HH', hh, [0, 17, -1]), ('LL', ll, [17, 12, 0, -3, -1])]:
        print(name, ' '.join('%d%d=%d' % (*key, value)
                             for key, value in sorted(table.items())))
        bad = sum(assigned[i] + assigned[j] > w
                  for (i, j), w in table.items())
        overcharge = [20 if v == 17 else v for v in assigned]
        control = sum(overcharge[i] + overcharge[j] > w
                      for (i, j), w in table.items())
        print('failures', bad, 'control failures', control)
        assert bad == 0 and control > 0
        controls.append(control)
    return controls


if __name__ == '__main__':
    direction = int(sys.argv[1])
    assert direction in (-1, 1)
    check(direction)
