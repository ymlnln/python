def get_shipping_cost(weight):
    """
    根据重量计算运费
    0 < weight ≤ 2    → 10元
    2 < weight ≤ 10   → 20元
    10 < weight ≤ 30  → 35元
    30 < weight ≤ 50  → 50元
    weight ≤ 0        → ValueError
    weight > 50       → ValueError
    """
    if weight <= 0:
        raise ValueError("重量必须大于 0")
    if weight > 50:
        raise ValueError("重量不能超过 50kg")
    
    if weight <= 2:
        return 10
    elif weight <= 10:
        return 20
    elif weight <= 30:
        return 35
    else:
        return 50