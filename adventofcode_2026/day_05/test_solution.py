import pytest

from .solution import push, solve, solve2

DATA = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def test_solve():
    assert solve(DATA) == 4268

def test_solve2():
    assert solve2(DATA) == 35332647


@pytest.mark.parametrize(
    'b, start, result',
    (
        # append
        ("[1]", "0", "1" ),
        ("[1]", "1", "11" ),
        # multiplay
        ("[*11]", "0", "0" ),
        ("[*11]", "123", "1353" ),
        # divide
        ("[/7]", "118", "16" ),
        ("[/7]", "16", "2" ),
        # replace
        ("0->8", "0", "8"),
        ("1->8", "101", "808"),
        # octal
        ("oct", "123", "173"),
        ("oct", "173", "255"),
        # remove
        ("bksp", "173", "17"),
        ("bksp", "1", "0"),
    )
)
def test_push(b, start, result):
    assert push(b, start) == result
