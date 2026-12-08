def add(a, b):
    try:
        return float(a) + float(b)
    except ValueError:
        return "Ошибка: введены не числа"

def subtract(a, b):
    try:
        return float(a) - float(b)
    except ValueError:
        return "Ошибка: введены не числа"