# /app/tools.py


# Арифметические инструменты
def multiply(a: int, b: int) -> int:
    """Умножение a и b.

    Args:
        a: первое int
        b: второе int
    """
    return a * b


def add(a: int, b: int) -> int:
    """Сложение a and b.

    Args:
        a: первое int
        b: второе int
    """
    return a + b


def divide(a: int, b: int) -> float:
    """Деление a and b.

    Args:
        a: первое int
        b: второе int
    """
    return a / b


tools = [add, multiply, divide]
