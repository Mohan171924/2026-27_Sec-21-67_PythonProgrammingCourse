def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Example usage
print_details(name="Alice", age=30, city="New York")