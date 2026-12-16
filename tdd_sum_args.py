def sum_args(*args):
    return sum(args)


def test_zero_arguments():
    assert sum_args() == 0

def test_one_argument():
    assert sum_args(7) == 7

def test_multiple_arguments():
    assert sum_args(3, 4, 5) == 12