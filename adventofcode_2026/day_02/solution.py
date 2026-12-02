"""title

https://adventofcode.com/2026/day/2

"""
import itertools
from collections import Counter

WAYPOINTS = "roygbv"


def find_next_point(current_i, target):
    i = WAYPOINTS.index(target)
    if i == current_i:
        return 6, i
    elif i > current_i:
        return i - current_i, i
    else:
        return 6 - current_i + i, i


def solve(data):
    current_i = 0
    way_length = 0
    for target in data:
        step_length, current_i = find_next_point(current_i, target)
        way_length += step_length
    return way_length


def possible():
    p = list(itertools.permutations("roygbv", 2))
    pd = {}
    for t1, t2 in p:
        k = f"{t1}{t2}"
        i = WAYPOINTS.index(t1)
        s, _ = find_next_point(i, t2)
        pd[k] = s
    return pd


def find_farest(current, available, possible_ways):
    if current in available:
        return 6, current
    m = [(possible_ways[f"{current}{i}"], i) for i in available]
    return max(m)


def solve2(data):
    possible_ways = possible()
    d = dict(Counter(data))
    letter = "r"
    way  = 0
    while len(d) > 0:
        step, letter = find_farest(letter, d.keys(), possible_ways)
        way += step
        if d[letter] == 1:
            d.pop(letter)
        else:
            d[letter] -= 1
    return way


if __name__ == '__main__':
    input_data = open('input_data.txt').read()
    result = solve(input_data)
    print(f'Example1: {result}')

    result = solve2(input_data)
    print(f'Example2: {result}')
