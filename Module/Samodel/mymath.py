class Error(Exception):
    pass
def add(a, b):
    return a + b
def city(a, b):
    return a - b
def mul(a, b):
    return a * b
def de(a, b):
    if b == 0:
        raise Error('Нельзя делить ноль!')
    return a / b