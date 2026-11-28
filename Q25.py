# Q25: Compare strings ignoring case
first = input("Enter first string: ")
second = input("Enter second string: ")
if first.lower() == second.lower():
    print("Strings are equal ignoring case.")
else:
    print("Strings are different.")
