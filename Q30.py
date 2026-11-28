# Q30: Count even and odd list elements
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even = odd = 0
for number in numbers:
    if number % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even elements =", even)
print("Odd elements =", odd)
