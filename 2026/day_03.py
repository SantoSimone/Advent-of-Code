import itertools
import math

import python_utils


def d3p1(lines: list[str]):
    # Only check coordinates on the same row and column of first coord (i1,j1)
    grid = python_utils.parse_grid(lines)
    squares = 0
    all_trees_coords = [(i, j) for (i, j), c in grid.items() if c == "#"]

    for i1, j1 in all_trees_coords:
        possible_trees = filter(lambda c: c[0] == i1 or c[1] == j1, all_trees_coords)
        for (i2, j2), (i3, j3) in itertools.combinations(possible_trees, 2):
            s1 = j2 - j1
            s2 = i3 - i1

            if s1 != s2:
                continue

            i4, j4 = i3, j2
            if (i4, j4) not in all_trees_coords:
                continue

            s3 = i4 - i2
            s4 = j4 - j3
            if s1 == s3 == s4:
                squares += 1

    return squares


def d3p2(lines: list[str]):
    grid = python_utils.parse_grid(lines)
    squares = set()
    all_trees_coords = {(i, j) for (i, j), c in grid.items() if c == "#"}

    # We can actually use some 2D geometry
    for (i1, j1), (i2, j2) in itertools.combinations(all_trees_coords, 2):
        di = i2 - i1
        dj = j2 - j1

        i3, j3 = i1 - dj, j1 + di
        i4, j4 = i2 - dj, j2 + di
        if (i3, j3) in all_trees_coords and (i4, j4) in all_trees_coords:
            squares.add(frozenset(sorted([(i1, j1), (i2, j2), (i3, j3), (i4, j4)])))

    return len(squares)


if __name__ == "__main__":
    day, year = 3, 2026
    lines = python_utils.get_input_as_lines(day, year)
    print(f"Part 1: {d3p1(lines)}")
    print(f"Part 2: {d3p2(lines)}")
