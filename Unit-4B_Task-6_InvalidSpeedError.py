class InvalidSpeedError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

# Function to check speed
def check_speed(speed):
    if speed < 0:
        raise InvalidSpeedError("Speed cannot be negative.")
    elif speed > 200:
        raise InvalidSpeedError("Speed exceeds the maximum limit.")
    else:
        print("Speed is valid.")

# Example usage
try:
    check_speed(-10)
except InvalidSpeedError as e:
    print("Error:", e.message)

try:
    check_speed(250)
except InvalidSpeedError as e:
    print("Error:", e.message)

try:
    check_speed(100)
except InvalidSpeedError as e:
    print("Error:", e.message)