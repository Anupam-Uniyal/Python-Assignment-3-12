# Q44: Difference between copy() and direct assignment
original = [1, 2, 3]
copied = original.copy()
assigned = original
original.append(4)
print("Original:", original)
print("Using copy():", copied)
print("Using assignment:", assigned)
