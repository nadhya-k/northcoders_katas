def are_ordered(list_nums):

    if len(list_nums) == 0:
        return False
    else:
        if list_nums == sorted(list_nums):
            return True
        else:
            return False
        


def test_input_empty_list():
    assert are_ordered([]) == False

def test_input_list_is_ordered():
    assert are_ordered([1, 2, 9]) == True

def test_input_list_is_not_ordered():
    assert are_ordered([3, 7, 1, 5]) == False