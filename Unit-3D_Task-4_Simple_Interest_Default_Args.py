def simple_interest(principal, rate, time=1):
    return (principal * rate * time) / 100

# Example usage
principal = 1000
rate = 5
time = 2
print("Simple Interest:", simple_interest(principal, rate, time))
print("Simple Interest (default time):", simple_interest(principal, rate))