balance = 1000  # Global variable

def deposit(amount):
    global balance
    balance += amount

def withdraw(amount):
    global balance
    balance -= amount

def print_balance():
    print(f"Current balance: ${balance}")

# Example usage
print_balance()
deposit(500)
print_balance()
withdraw(200)
print_balance()