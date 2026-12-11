def add_to_cart(**kwargs):
    for item, quantity in kwargs.items():
        print(f"Adding {quantity} {item}(s) to the cart.")

# Example usage
add_to_cart(apples=5, bananas=3, oranges=2)