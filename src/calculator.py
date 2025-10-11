"""
Калькулятор обратной польской нотации.
Принимает токенизирование выражение и считает результат.
Поддерживает функции +, -, *, /, //, %, **.
Скобки не влияют на последовательность выполнения.
Единственный функционал скобок - ~(...). Подставляет унарный минус
к выражению в скобках.
Возвращает одно число - ответ.
Проверяет ошибки в вводе выражения.
"""
from .stack import Stack
from .constants import OPERATIONS
from .errors import InvalidInput, CalculatorError


def calculate(expr: list[str]) -> float:
    stack = Stack()
    brackets = Stack()

    for i in range(len(expr)):
        if expr[i] == "-(" or expr[i] == "(":
            if expr[i+1] in OPERATIONS:
                raise InvalidInput("Неправильная последовательность скобок.")
            brackets.push(i)
        elif expr[i] == ")":
            if brackets.size() == 0 or stack.size() == 0:
                raise InvalidInput("Неправильная последовательность скобок.")
            if expr[i-1] not in OPERATIONS and expr[i-2] not in ["(", "-("]:
                raise InvalidInput("Неправильная последовательность скобок.")

            bracket = int(brackets.pop())
            try:
                calculate(expr[bracket+1:i])
            except CalculatorError:
                raise InvalidInput("Неправильная последовательность скобок.")
            else:
                if expr[bracket] == "-(":
                    item = stack.pop()
                    stack.push((-1) * item)
        elif expr[i] in OPERATIONS:
            if stack.size() < 2:
                raise InvalidInput("Неправильный ввод.")
            a, b = stack.double_pop()
            if expr[i] in ["%", "//"]:
                if not (a.is_integer() and b.is_integer()):
                    raise InvalidInput(
                        "Для целочисленных операций требуются целочисленные"
                        " аргументы.")
            if expr[i] in ["%", "//", "/"] and b == 0:
                raise InvalidInput("Деление на 0 недопустимо.")
            if expr[i] == "**":
                if a == 0 and b <= 0:
                    raise InvalidInput(
                        "Возведение 0 допустимо только в положительную "
                        "степень.")
                if a < 0 and not (b.is_integer()):
                    raise InvalidInput(
                        "Возведение отрицательного числа в дробную степень "
                        "недопустимо.")

            result = OPERATIONS[expr[i]](a, b)
            stack.push(result)
        else:
            stack.push(float(expr[i]))
    if brackets.size() != 0:
        raise InvalidInput("Неправильная последовательность скобок.")
    if stack.size() != 1:
        raise InvalidInput("Неправильный ввод.")
    result = float(stack.pop())
    if result.is_integer():
        result = int(result)

    return result
