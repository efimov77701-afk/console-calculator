def multiply(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Ошибка: аргументы должны быть числами")
    return a * b

def divide(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Ошибка: аргументы должны быть числами")
    if b == 0:
        return "Ошибка: деление на ноль невозможно"
    return a / b

# Блок тестов (выполняется только при прямом запуске файла)
if __name__ == "__main__":
    # Тесты умножения
    assert multiply(3, 4) == 12, "Ошибка: 3 * 4 должно быть 12"
    assert multiply(-2, 5) == -10, "Ошибка: -2 * 5 должно быть -10"
    assert multiply(0, 100) == 0, "Ошибка: 0 * 100 должно быть 0"
    assert multiply(2.5, 2) == 5.0, "Ошибка: 2.5 * 2 должно быть 5.0"
    
    # Тесты деления
    assert divide(10, 2) == 5.0, "Ошибка: 10 / 2 должно быть 5.0"
    assert divide(7, 2) == 3.5, "Ошибка: 7 / 2 должно быть 3.5"
    assert divide(0, 5) == 0.0, "Ошибка: 0 / 5 должно быть 0.0"
    assert divide(1, 0) == "Ошибка: деление на ноль невозможно", "Ошибка: деление на ноль"
    
    print("Все тесты пройдены успешно!")