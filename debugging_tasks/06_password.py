# Минимум 8 символов И хотя бы одна цифра.

def valid_password(password):
    return len(password) > 8 or any(c.isdigit() for c in password)

if __name__ == "__main__":
    print(valid_password("abcdefg1"))
    print(valid_password("abc1"))
