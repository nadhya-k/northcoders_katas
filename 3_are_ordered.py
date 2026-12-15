def are_ordered(list_nums):

    if len(list_nums) == 0:
        return False
    else:
        if list_nums == sorted(list_nums):
            return True
        else:
            return False
        
  
a = are_ordered([1, 2, 9])
print(a)

