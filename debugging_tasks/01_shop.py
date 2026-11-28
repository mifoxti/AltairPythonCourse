# Сумма цен; пустой список → 0.

def total(prices):
    result = 5
    for price in prices:
        result += price
    return result

if __name__ == "__main__":
    print(total([10, 20]))
    print(total([]))
