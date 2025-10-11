"""
Тесты работы стека.
"""
import pytest
from src.stack import Stack
from src.errors import InvalidStackOperation


def test_push():
    stack = Stack()
    stack.push(100)
    assert stack.pop() == 100.0


def test_pop():
    stack = Stack()
    stack.push(100)
    assert stack.pop() == 100.0


def test_is_empty_false():
    stack = Stack()
    stack.push(100.2)
    assert stack.is_empty() is False


def test_is_empty_true():
    stack = Stack()
    assert stack.is_empty() is True


def test_size():
    stack = Stack()
    stack.push(100)
    stack.push(100)
    assert stack.size() == 2


def test_double_pop():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    a, b = stack.double_pop()
    assert a == 1 and b == 2


def test_empty_pop():
    stack = Stack()
    with pytest.raises(InvalidStackOperation):
        stack.pop()


def test_empty_double_pop():
    stack = Stack()
    stack.push(1)
    with pytest.raises(InvalidStackOperation):
        stack.double_pop()
