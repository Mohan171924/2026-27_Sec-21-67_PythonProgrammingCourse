text = input("Enter a string: ")
cleaned_text = ''.join(c.lower() for c in text if c.isalnum())
is_palindrome = cleaned_text == cleaned_text[::-1]
if is_palindrome:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")