import math

def get_century(year):

    century_integer = math.ceil(year/100)

    century_string = str(century_integer)

    if century_string[-1] == "1":
        century_string += "st"
    elif century_string[-1] == "2":
        century_string += "nd"
    elif century_string[-1] == "3":
        century_string += "rd"
    else:
        century_string += "th"

    return f'{century_string} century'

def test_century_ending_in_1():
    assert get_century(3026) == "31st century"

def test_century_ending_in_2():
    assert get_century(9145) == "92nd century"
