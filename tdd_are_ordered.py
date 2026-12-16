def are_ordered(numbers):
    if numbers == []:
        return False
    elif numbers == sorted(numbers):
        return True
    else:
        return False


def test_if_empty_return_false():
    assert are_ordered([]) == False
def test_if_unordered_return_true():
    assert are_ordered([1,2,9,6]) == False    
def test_if_ordered_return_true():
    assert are_ordered([1,2,3,6]) == True


#pytest tdd_are_ordered.py
