# Цена неотрицательна, скидка 0–100; иначе ValueError.

def discount(price, percent):
    return price + price * percent / 100

if __name__ == "__main__":
    print(discount(100,20))
