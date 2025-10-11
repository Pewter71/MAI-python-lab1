"""
Функция запуска калькулятора.
"""
from .calculator import calculate
from .tokenizer import tokenize


def main() -> None:
    calculator_input: str = input()
    tokenized_input = tokenize(calculator_input)
    result = calculate(tokenized_input)
    print(result)


if __name__ == "__main__":
    main()
