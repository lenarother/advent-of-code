"""Day 6: Obscured Airfield

https://adventofcode.com/2026/day/6

"""
import copy


def parse(data):
    lights = dict()
    for l in data.strip().split('\n'):
        k, v = l.split('-')
        lights[int(k)] = set(int(i) for i in v.split(","))
    return lights


def complete(lights):
    for k, v in copy.copy(lights).items():
        for i in v:
            if i not in lights:
                lights[i] = set()
            lights[i].add(k)
    return lights


def categorize(lights):
    lights2 = dict()
    lights3 = dict()
    lights4 = dict()
    for k, v in lights.items():
        if len(v) == 2:
            lights2[k] = v
        elif len(v) == 3:
            lights3[k] = v
        else:
            lights4[k] = v
    return lights2, lights3, lights4


def reverse_grid(grid):
    # light: position -> position: light
    reversed_grid = dict()
    for k, v in grid.items():
        reversed_grid[v] = k
    return reversed_grid


def find_grid(lights2, lights3, lights4):
    grid = dict()

    start_key = list(lights2.keys())[0]
    next_values = lights2.pop(start_key)
    grid[start_key] = (0, 0)

    found = True
    counter = 1

    while found:
        found = False
        for i in next_values:
            if i in lights3:
                grid[i] = (counter, 0)
                next_values = lights3.pop(i)
                counter += 1
                found = True
                break
            if i in lights2:
                grid[i] = (counter, 0)
                next_values = lights2.pop(i)
                found = False

    found = True
    next_counter = 1

    while found:
        found = False
        for i in next_values:
            if i in lights3:
                grid[i] = (counter, next_counter)
                next_values = lights3.pop(i)
                next_counter += 1
                found = True
                break
            if i in lights2:
                grid[i] = (counter, next_counter)
                next_values = lights2.pop(i)
                found = False

    found = True
    counter = counter - 1

    while found:
        found = False
        for i in next_values:
            if i in lights3:
                grid[i] = (counter, next_counter)
                next_values = lights3.pop(i)
                counter -= 1
                found = True
                break
            if i in lights2:
                grid[i] = (counter, next_counter)
                next_values = lights2.pop(i)
                found = False

    found = True
    next_counter = next_counter - 1

    while found:
        found = False
        for i in next_values:
            if i in lights3:
                grid[i] = (0, next_counter)
                next_values = lights3.pop(i)
                next_counter -= 1
                found = True
                break
            if i in lights2:
                grid[i] = (0, next_counter)
                next_values = lights2.pop(i)
                found = False

    reversed_grid = reverse_grid(grid)

    while lights4:
        for k, v in copy.copy(lights4).items():
            connected = []
            for i in v:
                if i in grid:
                    connected.append(grid[i])
            if len(connected) >= 2:
                if len(connected) == 2:
                    x1, y1 = connected[0]
                    x2, y2 = connected[1]
                    if x1 == x2 or y1 == y2:
                        continue
                    candidate1 = (x1, y2)
                    candidate2 = (x2, y1)
                    if candidate1 in reversed_grid:
                        grid[k] = candidate2
                        reversed_grid[candidate2] = k
                    elif candidate2 in reversed_grid:
                        grid[k] = candidate1
                        reversed_grid[candidate1] = k
                else:
                    x1, y1 = connected[0]
                    x2, y2 = connected[1]
                    x3, y3 = connected[2]
                    if x1 != x2 and y1 != y2:
                        candidate1 = (x1, y2)
                        candidate2 = (x2, y1)
                    elif x1 != x3 and y1 != y3:
                        candidate1 = (x1, y3)
                        candidate2 = (x3, y1)
                    elif x2 != x3 and y2 != y3:
                        candidate1 = (x2, y3)
                        candidate2 = (x3, y2)
                    if candidate1 in reversed_grid:
                        grid[k] = candidate2
                        reversed_grid[candidate2] = k
                    elif candidate2 in reversed_grid:
                        grid[k] = candidate1
                        reversed_grid[candidate1] = k

                lights4.pop(k)

    return grid, reversed_grid


def rotate_point(x, y, height=41):
    new_x = (height - 1) - y
    new_y = x
    return (new_x, new_y)


def rotate_grid(grid, height=41):
    new_grid = dict()
    for k, v in grid.items():
        new_grid[k] = rotate_point(*v)
    return new_grid


def solve(data, p=(20, 20)):
    lights = parse(data)
    lights = complete(lights)
    lights2, lights3, lights4 = categorize(lights)
    grid, reversed_grid =find_grid(lights2, lights3, lights4)
    return reversed_grid[p]


def solve2(data, light=2026):
    lights = parse(data)
    lights = complete(lights)
    lights2, lights3, lights4 = categorize(lights)
    grid, reversed_grid =find_grid(lights2, lights3, lights4)

    # found manually by printing how many rotations are needed
    # flipping not necessary
    grid = rotate_grid(grid)
    grid = rotate_grid(grid)
    grid = rotate_grid(grid)

    final_grid = dict()
    for k, v in grid.items():
        final_grid[k] = (v[0] + 20, v[1] + 26)

    return final_grid[light]


if __name__ == '__main__':
    input_data = open('input_data.txt').read()
    result = solve(input_data)
    print(f'Example1: {result}')

    result = solve2(input_data)
    print(f'Example2: {result}')
