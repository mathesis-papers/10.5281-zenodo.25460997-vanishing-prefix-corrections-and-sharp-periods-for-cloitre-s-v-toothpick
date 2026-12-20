"""Finite checks of the signed honeycomb coefficients in the note."""

from math import comb
from collections import Counter
from functools import lru_cache


@lru_cache(maxsize=256)
def births(height, column):
    cut = 2 * height - column
    frontier = {(0, 0, 0)}
    touched = set(frontier)
    counts = [1]
    while frontier:
        offers = Counter()
        for color, xpos, ypos in frontier:
            step = 2 * color - 1
            for next_x, next_y in ((xpos, ypos), (xpos + step, ypos), (xpos, ypos + step)):
                next_color = 1 - color
                vertex = (next_color, next_x, next_y)
                if (next_x >= 0 and next_y >= 0 and next_x + next_y < height
                        and 2 * next_x + next_y + next_color < cut and vertex not in touched):
                    offers[vertex] += 1
        touched.update(offers)
        frontier = {vertex for vertex, multiplicity in offers.items() if multiplicity == 1}
        counts.append(len(frontier))
    return counts


def coefficient(height, column, degree):
    wide = births(height, column)
    narrow = births(height, column + 1)
    time = 2 * height - column - 1 + degree
    return (wide[time] if time < len(wide) else 0) - (narrow[time] if time < len(narrow) else 0)


def main():
    first_lists = ((0, 1, 1, 0), (0, 0, 0, 1, 1, 1, 1, 0),
                   (0, 0, 0, 2, 1, -1, 1, 0))
    for degree, expected in enumerate(first_lists, start=1):
        actual = tuple(coefficient(16, column, degree) for column in range(len(expected)))
        if actual != expected:
            raise ValueError((degree, actual, expected))
    print("Period lists for j=1, 2, 3 agree with Proposition 43")
    for period_half in (4, 8, 16, 32):
        big = 4 * period_half
        small = 3 * period_half
        cases = 0
        nonzero = 0
        for degree in range(2, period_half):
            for column in range(degree - 1):
                baseline = coefficient(big, column, degree)
                if not baseline == coefficient(small, column, degree) == coefficient(
                        big, column + 2 * period_half, degree):
                    raise ValueError((period_half, degree, column))
                cases += 1
                nonzero += int(baseline != 0)
        print(f"P={period_half}: {cases} prefix comparisons, {nonzero} with nonzero common coefficient")
    for degree, column in ((64, 0), (65, 1), (95, 93), (127, 125)):
        baseline = coefficient(512, column, degree)
        if not baseline == coefficient(384, column, degree) == coefficient(512, column + 256, degree):
            raise ValueError((128, degree, column))
        print(f"P=128, j={degree}, c={column}: common coefficient {baseline}")

    for q in (1, 2, 4, 8, 16, 32, 64, 128):
        difference = coefficient(4*q, 3*q-1, q) - coefficient(4*q, q-1, q)
        if difference != 1:
            raise ValueError((q, difference))
    print("Half-period differences equal 1 for q = 1, 2, 4, 8, 16, 32, 64, 128")

    for j in range(1, 16):
        p = 2 << j.bit_length()
        row = [coefficient(64, c, j) for c in range(p + 17)]
        window = [sum(comb(n, c)*row[c] for c in range(n+1)) for n in range(len(row))]
        diff = window
        for _ in range(p):
            diff = [b-a for a, b in zip(diff, diff[1:])]
        if diff != window[:17]:
            raise ValueError((j, diff))
    print("Forward difference of order p_j equals the window for 1 <= j <= 15, 0 <= n <= 16")


if __name__ == '__main__':
    main()

