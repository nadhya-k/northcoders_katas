def sum_digits(nums):
    total = 0

    for n in str(nums):
        if n in "1234567890":
            total += int(n)

    return total

a = sum_digits(4.3)
print(a)

