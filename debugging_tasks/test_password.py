from importlib import import_module
valid_password = import_module("06_password").valid_password

def test_valid():
    assert valid_password("abcdefg1")

def test_short():
    # TODO: проверка короткого пароля
    pass

def test_no_digit():
    # TODO: проверка пароля без цифр
    pass
