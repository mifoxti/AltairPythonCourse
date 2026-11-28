# Доставка 300 до 1000, с 1000 бесплатно.

def delivery(total):
    return 0 if total > 1000 else 300

if __name__ == "__main__":
    print(delivery(1000))
