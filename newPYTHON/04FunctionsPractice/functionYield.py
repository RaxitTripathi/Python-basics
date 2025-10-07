def natural_numbers():
    n = 1
    while True:
        yield n
        n += 1

nums = natural_numbers()
for num in range(5):
    print(next(nums))
