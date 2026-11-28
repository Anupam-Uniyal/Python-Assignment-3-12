# Q04: Reverse a string without built-in reverse functions
text = input("Enter a string: ")
reverse = ""
for ch in text:
    reverse = ch + reverse
print("Reversed string =", reverse)
