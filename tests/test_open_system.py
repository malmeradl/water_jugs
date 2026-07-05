import pytest

from open_system_oop.open_system import OpenSystemJugSolver


# тест конструктора с валидными данными
def test_constructor():
    open_system = OpenSystemJugSolver(3, 7)
    #первый кувшин всегда больше по обьему
    assert open_system.jug_1.volume == 7
    assert open_system.jug_2.volume == 3
    assert open_system.jug_1.current_volume == 0
    assert open_system.jug_2.current_volume == 0


# тест конструктора с отрицательным обьемом
def test_constructor_with_error_for_negative_volume():
    with pytest.raises(ValueError):
        OpenSystemJugSolver(-3, 7)


# теста конструктора с нулевым обьемом
def test_constructor_with_error_for_zero_volume():
    with pytest.raises(ValueError):
        OpenSystemJugSolver(0, 7)


# тест решения задачи на переливание в открытой системе
def test_open_system_solve():
    open_system = OpenSystemJugSolver(5, 4)
    instruction = open_system.solve(3)
    assert instruction
