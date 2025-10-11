"""
Тесты работы токенайзера.
"""
import pytest
from src.errors import InvalidInput
from src.tokenizer import tokenize


def test_empty_expr():
    input = ""
    with pytest.raises(InvalidInput):
        tokenize(input)


def test_invalid_symbol():
    input = "2 d +"
    with pytest.raises(InvalidInput):
        tokenize(input)


def test_invalid_spaces():
    input = "2  2 +"
    with pytest.raises(InvalidInput):
        tokenize(input)


def test_pop():
    input = "~2 2 +"
    expr = tokenize(input)
    assert expr == ["-2", "2", "+"]
