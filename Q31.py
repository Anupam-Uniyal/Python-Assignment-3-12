# Q31: Insert an element at a specified position
numbers = [10, 20, 40, 50]
position = int(input("Enter index for insertion: "))
value = int(input("Enter value: "))
if position >= 0 and position <= len(numbers):
    numbers.insert(position, value)
    print(numbers)
else:
    print("Invalid position")
