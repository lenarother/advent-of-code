"""Day 3: Foggy Forest

https://adventofcode.com/2026/day/3

"""
from santa_helpers.parse import parse_grid_to_dict


def get_square(p1, p2, rotated=True):
    if p1 == p2:
        return None

    x1, y1 = p1
    x2, y2 = p2

    if not rotated and not (x1 == x2 or y1 == y2):
        return None

    if x1 > x2 or y1 > y2:
        return None

    dx = x2 - x1
    dy = y2 - y1

    return (x1 - dy, y1 + dx), (x2 - dy, y2 + dx)


def solve(data, rotated=False):
    forest = parse_grid_to_dict(data)
    with_tree = [k for k, v in forest.items() if v == "#"]
    forest_trees = {k: "#" for k, v in forest.items() if v == "#"}
    squares = set()

    for p1 in with_tree:
        for p2 in with_tree:
            if result := get_square(p1, p2, rotated):
                c, d = result
                if c in forest_trees and d in forest_trees:
                    squares.add(tuple(sorted([p1, p2, c, d])))

    return len(squares)


if __name__ == '__main__':
    input_data = open('input_data.txt').read()

    result = solve(input_data, rotated=False)
    print(f'Example1: {result}')

    result = solve(input_data, rotated=True)
    print(f'Example2: {result}')
