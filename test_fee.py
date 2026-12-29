def calculate_fee(amount, rate):
    if not isinstance(amount, (int, float)) or not isinstance(rate, (int, float)):
        raise TypeError("Amount and rate must be numbers.")
    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    if rate < 0 or rate > 100:
        raise ValueError("Rate must be between 0 and 100.")
    
    return (amount * rate) / 100