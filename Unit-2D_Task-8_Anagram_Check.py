# Anagram Check
def are_anagrams(str1, str2):
    cleaned_str1 = ''.join(c.lower() for c in str1 if c.isalnum())
    cleaned_str2 = ''.join(c.lower() for c in str2 if c.isalnum())
    return sorted(cleaned_str1) == sorted(cleaned_str2)

# Example usage
string1 = input("Enter the first string: ")
string2 = input("Enter the second string: ")

if are_anagrams(string1, string2):
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")