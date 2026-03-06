import pytest

from factorial import factorial


def test_factorial_zero_and_one():
    assert factorial(0) == 1
    assert factorial(1) == 1


def test_factorial_typical_values():
    assert factorial(5) == 120
    assert factorial(7) == 5040


def test_factorial_larger_input():
    assert factorial(10) == 3_628_800


def test_factorial_type_error():
    with pytest.raises(TypeError):
        factorial(3.14)

    with pytest.raises(TypeError):
        factorial("5")


def test_factorial_negative_value_error():
    with pytest.raises(ValueError):
        factorial(-1)
