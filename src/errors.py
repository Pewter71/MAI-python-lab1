"""
Ошибки калькулятора.
"""


class CalculatorError(Exception):
    """Все ошибки калькулятора."""
    pass


class InvalidInput(CalculatorError):
    """Неправильный ввод."""

    def __init__(self, message: str):
        super().__init__(message)


class InvalidStackOperation(CalculatorError):
    """Неправильная работа со стеком."""

    def __init__(self, message: str):
        super().__init__(message)
