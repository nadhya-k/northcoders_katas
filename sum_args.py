def sum_args(*args):
    total = 0
    if len(args) == 0:
        return total
    else:
        for num in args:
            total += num
        return total


print(sum_args(2,3,4))


