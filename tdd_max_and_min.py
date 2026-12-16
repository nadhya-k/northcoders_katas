def nc_max(any_list_input):
    if len(any_list_input) == 0:
        return 0
    else: 
        return max(any_list_input)

def nc_min(any_list_input):
    if len(any_list_input) == 0:
        return 0
    else:
        return min(any_list_input)



def test_unordered_list():
    assert nc_max([3,8,6,4]) == 8
    assert nc_min([3,8,6,4]) == 3

def test_ordered_list():
    assert nc_max([1,2,3,4]) == 4
    assert nc_min([1,2,3,4]) == 1

def test_empty_list():
    assert nc_max([]) == nc_min([]) == 0