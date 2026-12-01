from .solution import solve, solve2

EXAMPLES = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def test_solve():
    assert solve(EXAMPLES) == 186276


def test_solve2():
    assert solve2(EXAMPLES) == 193050
