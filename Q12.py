# Q12: First and last occurrence of a character
text = input("Enter a string: ")
character = input("Enter a character: ")
print("First occurrence index =", text.find(character))
print("Last occurrence index =", text.rfind(character))
