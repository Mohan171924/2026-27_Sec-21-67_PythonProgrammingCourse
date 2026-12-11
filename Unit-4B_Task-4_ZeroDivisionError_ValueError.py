try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

try:
    number = int("abc")
except ValueError:
    print("Error: Invalid value for conversion to integer.")