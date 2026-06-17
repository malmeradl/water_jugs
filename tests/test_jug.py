import pytest

from open_system_oop.jug import Jug


# тест наполнения емкости
def test_fill():
    jug1 = Jug(3)
    jug1.fill()
    assert jug1.current_volume == 3


# тест опустошения емкости
def test_empty():
    jug1 = Jug(3)
    jug1.fill()
    jug1.empty()
    assert jug1.current_volume == 0


# тсет переливания
@pytest.mark.parametrize(
    "volume_jug_from, is_fill_j_f, volume_jug_to, is_fill_j_t, exp_water_j_f, exp_water_j_t",
    [  # из полного(3) в пустой(5)
        (3, True, 5, False, 0, 3),
        # из полного(5) в пустой(3)
        (5, True, 3, False, 2, 3),
        # из пустого(5) в пустой(3)
        (5, False, 3, False, 0, 0),
        # из полного(5) в полный(3)
        (5, True, 3, True, 5, 3),
    ],
)
def test_pour_to(
    volume_jug_from,
    is_fill_j_f,
    volume_jug_to,
    is_fill_j_t,
    exp_water_j_f,
    exp_water_j_t,
):
    jug_from = Jug(volume_jug_from)
    jug_to = Jug(volume_jug_to)

    if is_fill_j_f:
        jug_from.fill()
    if is_fill_j_t:
        jug_to.fill()

    jug_from.pour_to(jug_to)

    assert jug_from.current_volume == exp_water_j_f
    assert jug_to.current_volume == exp_water_j_t
