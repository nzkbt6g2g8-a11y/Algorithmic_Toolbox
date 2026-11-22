from itertools import product
from sys import stdin


def partition3_naive(values):
    for c in product(range(3), repeat=len(values)):
        sums = [None] * 3
        for i in range(3):
            sums[i] = sum(values[k] for k in range(len(values)) if c[k] == i)

        if sums[0] == sums[1] and sums[1] == sums[2]:
            return 1

    return 0


def partition3(values):
    assert 1 <= len(values) <= 20
    assert all(1 <= v <= 30 for v in values)

    total = sum(values)
    if total % 3 != 0:
        return 0
    target = total // 3
    n = len(values)


    dp = [False] * (target + 1)
    dp[0] = True
    for v in values:
        for s in range(target, v - 1, -1):
            if dp[s - v]:
                dp[s] = True
    if not dp[target]:
        return 0


    reachable = {(0, 0)}
    for v in values:
        new_reachable = set()
        for s1, s2 in reachable:

            if s1 + v <= target:
                new_reachable.add((s1 + v, s2))

            if s2 + v <= target:
                new_reachable.add((s1, s2 + v))

            new_reachable.add((s1, s2))
        reachable = new_reachable

    return 1 if (target, target) in reachable else 0


if __name__ == '__main__':
    input_n, *input_values = list(map(int, stdin.read().split()))
    assert input_n == len(input_values)
    print(partition3(input_values))
