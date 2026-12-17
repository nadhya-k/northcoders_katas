def grade_report(grade):
    if grade <60:
        return 'F'
    elif 60 <= grade <= 69:
        return 'D'
    elif 70 <= grade <= 79:
        return 'C'
    elif 80 <= grade <= 89:
        return 'B'
    else:
        return 'A'



def test_below_60():
    assert grade_report(56)== 'F'
def test_between_60_69():
    assert grade_report(66)== 'D'
def test_between_70_79():
    assert grade_report(76)== 'C'
def test_between_80_89():
    assert grade_report(86)== 'B'
def test_more_than_89():
    assert grade_report(96)== 'A'




# Write a function called grade_report that takes a score out of 100 and returns a letter grade, using the following bands:

#     90 and above: 'A'
#     80 to 89: 'B'
#     70 to 79: 'C'
#     60 to 69: 'D'
#     below 60: 'F'

# Example

# grade_report(95)
#   --> 'A'
# grade_report(82)
#   --> 'B'
# grade_report(59)
#   --> 'F'

# Discuss with your pair what should happen at the boundaries (e.g. exactly 90, exactly 80) before you write the conditionals. 