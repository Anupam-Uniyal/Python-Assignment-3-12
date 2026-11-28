# Q33: Delete an element using remove()
numbers = [10, 20, 30, 40, 50]
value = int(input("Enter value to remove: "))
if value in numbers:
    numbers.remove(value)
    print(numbers)
else:
    print("Element not found")
