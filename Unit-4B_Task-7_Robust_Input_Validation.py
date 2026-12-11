def get_valid_age():
    while True:
        try:
            age = int(input("Enter age: "))
            if age < 0:
                raise ValueError("Age cannot be negative.")
            return age
        except ValueError as err:
            print("Error:", err)

def get_valid_speed():
    while True:
        try:
            speed = float(input("Enter speed: "))
            if speed < 0:
                raise ValueError("Speed cannot be negative.")
            return speed
        except ValueError as err:
            print("Error:", err)