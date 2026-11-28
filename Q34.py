# Q34: Delete an element at an index using pop()
numbers = [10, 20, 30, 40, 50]
index = int(input("Enter index to remove: "))
if -len(numbers) <= index < len(numbers):
    removed = numbers.pop(index)
    print("Removed:", removed)
    print("List:", numbers)
else:
    print("Invalid index")
