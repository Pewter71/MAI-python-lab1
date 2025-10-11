"""
Тесты работы калькулятора.
"""
import pytest
from src.calculator import calculate
from src.tokenizer import tokenize
from src.errors import (
    InvalidInput
)


def test_single():
    expr = tokenize('1')
    res = calculate(expr)
    assert res == 1


def test_single_minus():
    expr = tokenize('~1')
    res = calculate(expr)
    assert res == -1


def test_single_plus():
    expr = tokenize('$1')
    res = calculate(expr)
    assert res == 1


def test_single_brackets():
    expr = tokenize('(1)')
    res = calculate(expr)
    assert res == 1


def test_single_brackets_minus_in():
    expr = tokenize('(~1)')
    res = calculate(expr)
    assert res == -1


def test_single_brackets_minus_out():
    expr = tokenize('~(1)')
    res = calculate(expr)
    assert res == -1


def test_single_brackets_plus_in():
    expr = tokenize('($1)')
    res = calculate(expr)
    assert res == 1


def test_single_brackets_plus_out():
    expr = tokenize('$(1)')
    res = calculate(expr)
    assert res == 1


def test_add():
    expr = tokenize('10 23 +')
    res = calculate(expr)
    assert res == 33


def test_minus():
    expr = tokenize('67 67 -')
    res = calculate(expr)
    assert res == 0


def test_complex_1():
    expr = tokenize('67 67 - 23 +')
    res = calculate(expr)
    assert res == 23


def test_complex_2():
    expr = tokenize('67 67 - 23 *')
    res = calculate(expr)
    assert res == 0


def test_complex_3():
    expr = tokenize('10 2 - 23 +')
    res = calculate(expr)
    assert res == 31


def test_complex_4():
    expr = tokenize('3 1 * 3 **')
    res = calculate(expr)
    assert res == 27


def test_complex_5():
    expr = tokenize('3 4 + 5 2 - *')
    res = calculate(expr)
    assert res == 21


def test_complex_6():
    expr = tokenize('(~5 4 +)')
    res = calculate(expr)
    assert res == -1


def test_complex_7():
    expr = tokenize('~(5 4 *)')
    res = calculate(expr)
    assert res == -20


def test_complex_brackets_1():
    expr = tokenize('(3 4 +) (5 2 -) *')
    res = calculate(expr)
    assert res == 21


def test_complex_brackets_3():
    expr = tokenize('(5 4 +) (5 2 -) /')
    res = calculate(expr)
    assert res == 3


def test_complex_brackets_4():
    expr = tokenize('(5 4 *) (0 5 -) //')
    res = calculate(expr)
    assert res == -4


def test_complex_brackets_5():
    expr = tokenize('(8 (3 2 +) -) 4 *')
    res = calculate(expr)
    assert res == 12


def test_invalid_brackets_1():
    with pytest.raises(InvalidInput):
        expr = tokenize('1)')
        calculate(expr)


def test_invalid_brackets_2():
    with pytest.raises(InvalidInput):
        expr = tokenize('(1 2 +')
        calculate(expr)


def test_invalid_brackets_3():
    with pytest.raises(InvalidInput):
        expr = tokenize('(3 5) +')
        calculate(expr)


def test_invalid_input_1():
    with pytest.raises(InvalidInput):
        expr = tokenize('1 + 2')
        calculate(expr)


def test_invalid_input_2():
    with pytest.raises(InvalidInput):
        expr = tokenize('1 2 3 *')
        calculate(expr)


def test_zero_division():
    with pytest.raises(InvalidInput):
        expr = tokenize('2 0 /')
        calculate(expr)


def test_not_integer_division():
    with pytest.raises(InvalidInput):
        expr = tokenize('2 1.5 //')
        calculate(expr)


def test_invalid_pow_1():
    with pytest.raises(InvalidInput):
        expr = tokenize('0 ~4 **')
        calculate(expr)


def test_invalid_pow_2():
    with pytest.raises(InvalidInput):
        expr = tokenize('~3 1.5 **')
        calculate(expr)
