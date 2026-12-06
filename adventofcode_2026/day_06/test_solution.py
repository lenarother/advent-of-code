import pytest

from .solution import solve

DATA = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

EXAMPLES = (
    (DATA, 6, (1, 1)),
)


@pytest.mark.parametrize('data,expected,p', EXAMPLES)
def test_solve(data, expected, p):
    assert solve(data, p) == expected
