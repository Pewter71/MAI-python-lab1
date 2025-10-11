"""
Класс стэка для работы с обратной польской нотацией.
Поддерживает классические функции push, pop, is_empty, size,
а также дополнительную функцию double_pop для удобного извлечения
двух последних элементов.
"""

from .errors import InvalidStackOperation


class Stack:
    def __init__(self) -> None:
        self._data: list[float | str | int] = []

    def push(self, x: float | str | int) -> None:
        self._data.append(x)

    def pop(self) -> float | str | int:
        if not self._data:
            raise InvalidStackOperation(
                "Извлечение элемента из пустого стека.")
        return self._data.pop()

    def is_empty(self) -> bool:
        return not self._data

    def size(self) -> int:
        return len(self._data)

    def double_pop(self) -> tuple[float, float]:
        if self.size() < 2:
            raise InvalidStackOperation(
                "Извлечение 2 элементов из стека с размером меньше 2.")
        second = self.pop()
        first = self.pop()
        return float(first), float(second)
