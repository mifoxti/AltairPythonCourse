# Каждая пара — цена и количество. Сумма произведений.

def cart_total(items):
    total = 0
    for price, count in items:
        total += price
    return total

if __name__ == "__main__":
    print(cart_total([(100,2),(50,3)]))
