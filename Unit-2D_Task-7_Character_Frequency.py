text = input("Enter a string: ")
frequency = {}
for c in text:
    frequency[c] = frequency.get(c, 0) + 1
for char, count in frequency.items():
    print(f"'{char}': {count}")