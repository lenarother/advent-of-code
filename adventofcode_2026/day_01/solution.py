"""title

https://adventofcode.com/2026/day/1

"""
import math
from collections import Counter


def solve(data):
    counted = Counter([int(i) for i in data.strip().split('\n')])
    return math.prod(i[0] for i in counted.most_common(3))


def solve2(data):
    counted = Counter([int(i) for i in data.strip().split('\n')])
    tuples = [(x, y) for x, y in counted.items()]
    least_common = sorted(tuples, key=lambda x: x[1])[:3]
    return math.prod(i[0] for i in least_common)


if __name__ == '__main__':
    input_data = open('input_data.txt').read()
    result = solve(input_data)
    print(f'Example1: {result}')

    result = solve2(input_data)
    print(f'Example2: {result}')
