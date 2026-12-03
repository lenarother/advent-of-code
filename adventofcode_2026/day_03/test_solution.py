import pytest

from .solution import solve

E1 = """
#...#
.....
.....
.....
#...#
"""

E2 = """
#####
#####
#####
#####
#####
"""

E3 = """
.#...
....#
.....
#....
...#."""

E4 = """
#######
#######
#######
#######
#######
#######
#######
"""

E5 = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""

EXAMPLES = (
    (E1, 1),
    (E2, 30),
)

EXAMPLES2 = (
    (E1, 1),
    (E3, 1),
    (E4, 196),
    (E5, 6),
)


@pytest.mark.parametrize('data,expected', EXAMPLES)
def test_solve(data, expected):
    assert solve(data) == expected


@pytest.mark.parametrize('data,expected', EXAMPLES2)
def test_solve2(data, expected):
    assert solve(data, rotated=True) == expected
