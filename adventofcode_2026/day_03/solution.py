"""Day 3: Foggy Forest

https://adventofcode.com/2026/day/3

"""
from santa_helpers.parse import parse_grid_to_dict

def parse(grid):
    return parse_grid_to_dict(grid)

def get_square(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    if not (x1 == x2 or y1 == y2):
        return
    if x1 == x2:
        d = abs(y2 - y1)
        return (x1 + d, y1), (x2 + d, y2)
    if y1 == y2:
        d = abs(x2 - x1)
        return (x1, y1 + d), (x2, y2 + d)


def get_rotated_square(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    if x1 > x2:
        return
    if y1 > y2:
        return
    #if y1 > y2:
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    return (x1 - dy, y1 + dx), (x2 - dy, y2 + dx)

def solve(data):
    forest=parse(data)
    #print(forest)
    with_tree = [k for k, v in forest.items() if v =="#"]
    #print(with_tree)

    square_count = 0
    squares = set()

    for p1 in with_tree:
        for p2 in with_tree:
            if p1 == p2:
                continue
            #print("CHECK", p1, p2)
            result = get_square(p1, p2)
            #print("RESULT", result)

            if result is not None:
                c, d = result
                if c in with_tree and d in with_tree:
                    square_count += 1
                    s = sorted([p1, p2, c, d])
                    #print(s)
                    #print("---------------")
                    squares.add(tuple(s))

    #for i in squares:
    #    print(i)
    return len(squares)


def solve2(data):
    forest=parse(data)
    #print(forest)
    with_tree = [k for k, v in forest.items() if v =="#"]
    #print(with_tree)

    square_count = 0
    squares = set()

    for p1 in with_tree:
        for p2 in with_tree:
            if p1 == p2:
                continue
            #print("CHECK", p1, p2)
            result = get_square(p1, p2)
            #print("RESULT", result)

            if result is not None:
                c, d = result
                if c in with_tree and d in with_tree:
                    square_count += 1
                    s = sorted([p1, p2, c, d])
                    #print(s)
                    #print("---------------")
                    squares.add(tuple(s))

            result2 = get_rotated_square(p1, p2)
            if result2 is not None:
                c, d = result2
                if c in with_tree and d in with_tree:
                    square_count += 1
                    s = sorted([p1, p2, c, d])
                    if len(set(s)) == 4:
                    #print(s)
                    #print("---------------")
                        squares.add(tuple(s))

    #for i in squares:
    #    print(i)
    return len(squares)

if __name__ == '__main__':
    input_data = open('input_data.txt').read()
    result = solve(input_data)
    print(f'Example1: {result}')

    result = solve2(input_data)
    print(f'Example2: {result}')