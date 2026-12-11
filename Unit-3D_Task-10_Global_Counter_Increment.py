counter = 0

def increment_counter():
    global counter
    counter += 1

# Example usage
increment_counter()
print(f"Counter: {counter}")