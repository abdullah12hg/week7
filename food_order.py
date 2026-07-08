def calculate_total(price, quantity):
    # Validate price: must be a positive number
    if not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
        return "invalid price"

    # Validate quantity: must be a positive integer
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return "invalid quantity"

    return price * quantity