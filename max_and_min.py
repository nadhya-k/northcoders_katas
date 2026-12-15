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

max = nc_max([])
min = nc_min([3,7,4,9])

print(max)
print(min)