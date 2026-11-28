# Q05: Check palindrome string
text = input("Enter a string: ")
clean_text = text.lower().replace(" ", "")
if clean_text == clean_text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
