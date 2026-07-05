import pytest

from closed_system_graph.closed_system import ClosedSystemJugSolver


# тест с валидными данными
def test_constructor_sorts_volumes_desc():
    solver = ClosedSystemJugSolver(3, 7, 5)
    # Должны быть отсортированы: 7, 5, 3
    assert solver.volumes == (7, 5, 3)


# теста конструктора с отрицательным обьемом
def test_constructor_raises_on_negative_volume():
    with pytest.raises(ValueError):
        ClosedSystemJugSolver(-3, 7, 8)


# теста конструктора с нулевым обьемом
def test_constructor_raises_on_zero_volume():
    with pytest.raises(ValueError):
        ClosedSystemJugSolver(0, 7, 9)


# фикстура создающая обьект закрытая система с емкостями 5,7,3
@pytest.fixture
def default_system():
    return ClosedSystemJugSolver(5, 7, 3)


# тсет переливания
@pytest.mark.parametrize(
    "curr_status, idx_from, idx_to, exp_res",
    [
        ((4, 4, 0), 0, 1, (3, 5, 0)),  # приёмник заполняется не полностью
        ((0, 0, 1), 0, 1, (0, 0, 1)),  # источник пуст
        ((7, 5, 3), 0, 1, (7, 5, 3)),  # приёмник уже полный
        ((6, 2, 0), 0, 1, (3, 5, 0)),  # приёмник заполняется полностью
        ((2, 4, 0), 0, 2, (0, 4, 2)),  # источник опустошается полностью
    ],
)
def test_pour_to_for_graph(default_system, curr_status, idx_from, idx_to, exp_res):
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


# Тесты проверки решаемости задачи (_is_possible)
@pytest.mark.parametrize(
    "volumes, required, should_raise",
    [
        ((8, 5, 3), 4, False),  # НОД(8,5,3)=1, 4 делится на 1 -> ок
        ((6, 4, 2), 3, True),  # НОД=2, 3 не делится на 2 -> ошибка
        ((8, 5, 3), 11, True),  # целевой объём больше самого большого кувшина -> ошибка
        ((8, 5, 3), 0, False),  # 0 всегда достижим (уже есть)
        ((8, 5, 3), -4, True),  # целевой объём меньше 0 -> ошибка
    ],
)
def test_is_possible_logic(volumes, required, should_raise):
    solver = ClosedSystemJugSolver(*volumes)
    if should_raise:
        with pytest.raises(ValueError):
            solver._is_possible(required)
    else:
        assert solver._is_possible(required) is True


# Проверка, что для решаемой задачи возвращается непустой путь
def test_get_solve_returns_path(default_system):
    path = default_system.get_solve(4)  # 4 литра достижимо
    assert isinstance(path, list)
    assert len(path) >= 2  # минимум старт и один шаг
    assert path[0] == (7, 0, 0)  # старт всегда (max, 0, 0)


# Последний элоемент - состояние с целевым объёмом
def test_get_solve_contains_target(default_system):
    target = 4
    path = default_system.get_solve(target)
    final_state = path[-1]
    assert target in final_state


# Тест на корректность инструкции
def test_get_solve_str(default_system):
    instructions = default_system.get_solve_str(4)
    assert isinstance(instructions, list)
    # Всегда есть хотя бы одна запись(начальное состояние)
    assert len(instructions) > 0
    # Первая строка — про начальное состояние
    assert instructions[0].startswith("Начальное состояние")
