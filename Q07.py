# Q07: Count digits, alphabets and special characters
text = input("Enter a string: ")
digits = alphabets = special = 0
for ch in text:
    if ch.isalpha():
        alphabets += 1
    elif ch.isdigit():
        digits += 1
    else:
        special += 1
print("Alphabets =", alphabets)
print("Digits =", digits)
print("Special characters =", special)
