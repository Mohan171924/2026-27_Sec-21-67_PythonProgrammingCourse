try:
    # Code that might raise an exception
    result = 10 / 0
except ZeroDivisionError:
    # Handle the ZeroDivisionError
    print("Error: Division by zero is not allowed.")
except Exception as e:
    # Handle any other exception
    print(f"An error occurred: {e}")