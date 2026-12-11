x = 10  # Global variable

def print_values():
    y = 20  # Local variable
    print(f"Global variable: {x}")
    print(f"Local variable: {y}")

print_values()
print(f"Global variable: {x}")