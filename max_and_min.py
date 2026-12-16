def nc_max(numbs_list):
    if len(numbs_list) == 0:
        return 0
    else: 
        return max(numbs_list)
    
def nc_min(numbs_list):
    if len(numbs_list) ==0:
        return 0
    else:
        return min(numbs_list)


def test_empty_list():
    assert nc_max([]) == nc_min([]) == 0

def test_find_maximum():
    assert nc_max([3,7,4,9]) == 9

def test_find_minimum():
    assert nc_min([3,7,4,9]) == 3

