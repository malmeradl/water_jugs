import pytest

from closed_system_graph.closed_system import ClosedSystemJugSolver


# тест конструктора с валидными данными
def test_constructor():
    closed_system = ClosedSystemJugSolver(3, 7, 5)
    assert closed_system.volumes[0] == 7
    assert closed_system.volumes[1] == 5
    assert closed_system.volumes[2] == 3


# теста конструктора с отрицательным обьемом
def test_constructor_with_error_for_negative_volume():
    with pytest.raises(ValueError):
        ClosedSystemJugSolver(-3, 7, 8)


# теста конструктора с нулевым обьемом
def test_constructor_with_error_for_zero_volume():
    with pytest.raises(ValueError):
        ClosedSystemJugSolver(0, 7, 9)


# фикстура создающая обьект закрытая система с емкостями 5,7,3
@pytest.fixture
def default_system():
    return ClosedSystemJugSolver(5, 7, 3)


# тсет переливания
@pytest.mark.parametrize(
    "curr_status, idx_from, idx_to, exp_res",
    [  # из большого в средний
        ((4, 4, 0), 0, 1, (3, 5, 0)),
        # из пустого в пустой
        ((0, 0, 1), 0, 1, (0, 0, 1)),
        # из полного в полный
        ((7, 5, 3), 0, 1, (7, 5, 3)),
    ],
)
def test_pour_to_for_graph(curr_status, default_system, idx_from, idx_to, exp_res):
    status_after_pour = default_system._pour_to_for_graph(curr_status, idx_from, idx_to)
    assert status_after_pour == exp_res


# тест получения следующих состояний кувшинов(для графа)
def test_get_next_jug_status(default_system):
    res = default_system.get_next_jug_status((7, 0, 1))
    exp_res = {(2, 5, 1), (5, 0, 3), (7, 1, 0)}
    assert res == exp_res


# тест получения следующих состояний кувшинов(для графа) с пустыми кувшинами
def test_get_next_jug_status_with_empty_jugs(default_system):
    res = default_system.get_next_jug_status((0, 0, 0))
    assert len(res) == 0


# тест получения следующих состояний кувшинов(для графа) с полными кувшинами
def test_get_next_jug_status_with_full_jugs(default_system):
    res = default_system.get_next_jug_status((7, 5, 3))
    assert len(res) == 0
