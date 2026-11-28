# Q13: Check whether string starts and ends with a character
text = input("Enter a string: ")
character = input("Enter a character: ")
if len(character) == 1 and text.startswith(character) and text.endswith(character):
    print("String starts and ends with the given character.")
else:
    print("Condition is not satisfied.")
