def sum_digits(num):
    total = 0
    for digit in str(num):
        if digit in '1234567890':
            total += int(digit)
    return total 




#test
def test_one_digit():
    assert sum_digits(2)==2

def test_2_digits():
    assert sum_digits(23)==5

def test_decimal():
    assert sum_digits(3.4)==7

