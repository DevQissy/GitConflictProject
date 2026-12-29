def calculate_final_price(price, discount_percent):
    """
    Calculate the final price after applying a discount.

    Args:
        price: Original product price.
        discount_percent: Discount percentage (0 to 100).

    Returns:
        Final price rounded to two decimal places.
    """

    if price < 0:
        raise ValueError("Price cannot be negative")

    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")

    discount_amount = price * discount_percent / 100

    return round(price - discount_amount, 2)