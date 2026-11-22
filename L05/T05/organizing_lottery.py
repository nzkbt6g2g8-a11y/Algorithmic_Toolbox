from bisect import bisect_left, bisect_right
from sys import stdin


def points_cover_naive(starts, ends, points):
    assert len(starts) == len(ends)
    count = [0] * len(points)

    for index, point in enumerate(points):
        for start, end in zip(starts, ends):
            if start <= point <= end:
                count[index] += 1

    return count


def points_cover(starts, ends, points):
    events = []
    for s in starts:
        events.append((s, 0, -1))
    for e in ends:
        events.append((e, 2, -1))
    for i, p in enumerate(points):
        events.append((p, 1, i))


    events.sort()

    count = [0] * len(points)
    active = 0

    for coord, typ, idx in events:
        if typ == 0:
            active += 1
        elif typ == 2:
            active -= 1
        else:
            count[idx] = active

    return count


if __name__ == '__main__':
    data = list(map(int, stdin.read().split()))
    n, m = data[0], data[1]
    input_starts, input_ends = data[2:2 * n + 2:2], data[3:2 * n + 2:2]
    input_points = data[2 * n + 2:]

    output_count = points_cover(input_starts, input_ends, input_points)
    print(*output_count)
