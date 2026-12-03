import pytest

from calculadora import sumar, restar, multiplicar, dividir

def test_sumar():
    assert sumar(2, 3) == 5
    assert sumar(-1, 1) == 0
    assert sumar(0, 0) == 0

def test_restar():
    assert restar(5, 3) == 2
    assert restar(-1, 1) == -2
    assert restar(0, 0) == 0

def test_multiplicar():
    assert multiplicar(2, 3) == 6
    assert multiplicar(-1, 1) == -1
    assert multiplicar(0, 0) == 0

def test_dividir():
    assert dividir(6, 3) == 2
    assert dividir(-6, 3) == -2
    assert dividir(0, 1) == 0

    with pytest.raises(ValueError):
        dividir(6, 0)