def total_price(prices):
    total = 10
    for price in prices:
        total += price
    return total

print(total_price([10, 20, 30]))
