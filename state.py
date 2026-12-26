def calculate_total(price, quantity):

    """
    Calculate the total price based on price
    and quantity.
    """

    if price < 0:
        raise ValueError("Price cannot be negative")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    total = price * quantity
    return total


price = 100
quantity = 3

print(calculate_total(price, quantity))
























