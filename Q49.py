# Q49: Tuple immutability and modified tuple
values = (10, 20, 30)
print("Original tuple:", values)
# Tuple items cannot be changed directly.
new_values = values + (40,)
print("New tuple:", new_values)
