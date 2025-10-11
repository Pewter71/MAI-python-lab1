"""
Токенайзер для работы с обратной польской нотацией.
Принимает на вход выражение и разбивает его на отдельные элементы.
Возвращает список, кадждый элемент которого строка.
Обрабатывает начальные ошибки, связанные с вводом недопустимых символов и
лишних пробелов.
"""

import re
from .errors import InvalidInput


NUM = r"\d+(?:\.\d+)?"
pattern = rf"""
    \s*
    (
        \*\*            |   # двойная *
        //              |   # двойной /
        \*(?!\*)        |   # одиночная *
        /(?!/)          |   # одиночный /
        [+\-()%]         |   # одиночные токены: + - ( ) %
        [~$]?{NUM}       |        # число
        [~$]?[(]
    )
"""


TOKEN_RE2 = re.compile(pattern, re.VERBOSE)
WHITESPACE_VALIDATOR = re.compile(r"^\s|\s$|\s{2,}")


def tokenize(expr: str) -> list[str]:
    tokens = [m.group(1).replace("~", "-").replace("$", "")
              for m in TOKEN_RE2.finditer(expr)]
    if WHITESPACE_VALIDATOR.search(expr):
        raise InvalidInput("Недопустимый пробел в выражении.")
    matched_text = "".join(m.group(0) for m in TOKEN_RE2.finditer(expr))
    if matched_text != expr:
        raise InvalidInput("Недопустимый символ в выражении.")
    if len(tokens) == 0:
        raise InvalidInput("Пустой ввод.")

    return tokens
