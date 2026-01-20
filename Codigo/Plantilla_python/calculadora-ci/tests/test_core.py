import pytest
from calculadora.core import suma, resta, divide


def test_suma():
    assert suma(2, 3) == 5


def test_resta():
    assert resta(10, 4) == 6


def test_divide_ok():
    assert divide(10, 2) == 5


def test_divide_por_cero():
    with pytest.raises(ValueError):
        divide(10, 0)