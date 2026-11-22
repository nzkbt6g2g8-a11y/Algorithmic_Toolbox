import sys
from collections import namedtuple
from itertools import combinations
from math import sqrt


Point = namedtuple('Point', 'x y')


def distance_squared(first_point, second_point):
    return (first_point.x - second_point.x) ** 2 + (first_point.y - second_point.y) ** 2


def minimum_distance_squared_naive(points):
    min_distance_squared = float("inf")

    for p, q in combinations(points, 2):
        min_distance_squared = min(min_distance_squared,
                                   distance_squared(p, q))

    return min_distance_squared


def minimum_distance_squared(points):
    def closest_pair(px, py):
        n = len(px)
        if n <= 3:
            # Brute force for small sets
            min_d = sys.maxsize
            for i in range(n):
                for j in range(i + 1, n):
                    min_d = min(min_d, distance_squared(px[i], px[j]))
            return min_d

        mid = n // 2
        midpoint = px[mid]


        pyl = [p for p in py if p.x < midpoint.x or (p.x == midpoint.x and p.y < midpoint.y)]
        pyr = [p for p in py if not (p.x < midpoint.x or (p.x == midpoint.x and p.y < midpoint.y))]


        if len(pyl) > mid:
            pyl = pyl[:mid]
            pyr = py[mid:]
        elif len(pyr) > n - mid:
            pyr = pyr[-(n - mid):]
            pyl = py[:mid]

        dl = closest_pair(px[:mid], pyl)
        dr = closest_pair(px[mid:], pyr)
        d = min(dl, dr)


        strip = [p for p in py if abs(p.x - midpoint.x) ** 2 < d]


        min_d = d
        for i in range(len(strip)):
            for j in range(i + 1, min(i + 8, len(strip))):
                min_d = min(min_d, distance_squared(strip[i], strip[j]))
        return min_d


    px = sorted(points, key=lambda p: (p.x, p.y))
    py = sorted(points, key=lambda p: (p.y, p.x))
    return closest_pair(px, py)


if __name__ == '__main__':
    input_n = int(input())
    input_points = []
    for _ in range(input_n):
        x, y = map(int, input().split())
        input_point = Point(x, y)
        input_points.append(input_point)

    print("{0:.9f}".format(sqrt(minimum_distance_squared_naive(input_points))))
