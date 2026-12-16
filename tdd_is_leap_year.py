def is_leap_year(year):
    if year %4==0 and year %100==0 and year % 400==0:
        return True
    elif year %4==0 and year %100!=0:
        return True
    else:
        return False




def test_divisible_by_4_100_400():
    assert is_leap_year(800) == True
def test_divisible_by_4_and_not_100():
    assert is_leap_year(304) == True
def test_not_divisible_by_4():
    assert is_leap_year(5) == False


# Instructions

# Write a function called is_leap_year that takes a year as a number and returns True if it's a leap year, and False otherwise.

# A year is a leap year if it's divisible by 4, unless it's also divisible by 100 - in which case it's only a leap year if it's also divisible by 400.
# Example

# is_leap_year(2024)
#   --> True
# is_leap_year(1900)
#   --> False
# is_leap_year(2000)
#   --> True

# Talk through the three rules with your pair before coding - which order should you check them in? 