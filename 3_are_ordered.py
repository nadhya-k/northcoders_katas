def are_ordered(list_nums):

    if len(list_nums) == 0:
        return False
    else:
        if list_nums == sorted(list_nums):
            return True
        else:
            return False
        
  
#a = are_ordered([1, 2, 9])
#print(a)

def test_return_false_if_empty():
    assert are_ordered([]) == False

def test_return_false():
    assert are_ordered([1,2,4,3]) == False

def test_return_true():
    assert are_ordered([1,2,3,10]) == True
    


