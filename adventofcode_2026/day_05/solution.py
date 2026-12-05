"""Day 5: Rhythmic Factory

https://adventofcode.com/2026/day/5

"""
import itertools


def push(b:str, current:str):
    b = b.lstrip('[').rstrip(']')

    # Append
    if b.isdigit():
        if current == "0":
            return b
        return current + b

    # Multiply
    if b.startswith("*"):
        return str(int(b.lstrip("*")) * int(current))

    # Divide
    if b.startswith("/"):
        return str(int(current) // int(b.lstrip("/")))

    # replace
    if "->" in b:
        x, y = b.split("->")
        return current.replace(x, y)

    # octal
    if b == "oct":
        return oct(int(current))[2:]

    # remove
    if b == "bksp":
        if len(current) == 1:
            return "0"
        return current[:-1]


def controlled_push(b:str, current:str):
    result = push(b, current)
    if len(result) > 4:
        return current
    return result


def buttons_to_press(all_buttons, n):
    for i in range(1, n+1):
        for j in itertools.product(all_buttons, repeat=i):
            yield j


def solve(data, n=3):
    all_buttons = data.split(' ')
    possible_results = set()

    for buttons_perm in buttons_to_press(all_buttons, n):
        result = "0"
        for button in buttons_perm:
            result = controlled_push(button, result)
        possible_results.add(result)

    return sum([int(i) for i in possible_results])


def solve2(data):
    all_buttons = data.split(' ')
    to_check = {"0"}
    final = set()

    while len(to_check) != 0:
        v = to_check.pop()
        if v not in final:
            final.add(v)
            for button in all_buttons:
                result = controlled_push(button, v)
                if result not in final:
                    to_check.add(result)

    return sum(int(i) for i in final)


if __name__ == '__main__':
    input_data = open('input_data.txt').read()
    result = solve(input_data)
    print(f'Example1: {result}')

    result = solve2(input_data)
    print(f'Example2: {result}')
