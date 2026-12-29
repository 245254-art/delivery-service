def calculate_fee(kind, quantity):
    rates = {
        "standard": 100,
        "priority": 150,
        "express": 200
    }

    if kind not in rates:
        raise ValueError(f"Unknown parcel type: {kind}")

    if quantity <= 0:
        raise ValueError("Quantity must be a positive number")

    return quantity * rates[kind]


fee_standard = calculate_fee("standard", 5)
fee_priority = calculate_fee("priority", 3)
fee_express = calculate_fee("express", 4)

print(f"Fee Standard: {fee_standard}, Fee Priority: {fee_priority}, Fee Express: {fee_express}")