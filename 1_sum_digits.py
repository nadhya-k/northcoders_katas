def sum_digits(nums):
    total = 0

    for n in str(nums):
        if n in "1234567890":
            total += int(n)

    return total


def test_float_input():
    assert sum_digits(4.3) == 7

def test_integer_input():
    assert sum_digits(21) == 3


# test suite
def test_float_input():
    assert sum_digits(4.3) ==7

def test_float_input():
    assert sum_digits(21) ==3