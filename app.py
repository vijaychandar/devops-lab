def apply_discount(price: float, percent: float) -> float:
    if percent < 0 or percent > 100:
        raise ValueError("Discount must be between 0 and 100")
    return round(price * (1 - percent / 100), 2)
