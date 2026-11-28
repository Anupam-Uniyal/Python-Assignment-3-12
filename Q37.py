# Q37: Find second-largest distinct element
numbers = [10, 20, 4, 45, 99, 99]
unique_numbers = list(set(numbers))
unique_numbers.sort()
if len(unique_numbers) >= 2:
    print("Second largest =", unique_numbers[-2])
else:
    print("Second-largest element does not exist.")
