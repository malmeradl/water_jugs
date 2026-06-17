import math

from open_system_oop.jug import Jug


class OpenSystemJugSolver:
    """класс решает задачу с открытой системой(бесконечным источником) и 2 емкостями методами ооп"""

    def __init__(self, jug_volume1, jug_volume2) -> None:
        # проверка обьемы кувшинов > 0
        if jug_volume1 <= 0 or jug_volume2 <= 0:
            raise ValueError("Обьемы кувшинов должны быть > 0.")

        # создаем емкости заданных обьемов так, что jug1 > jug2
        self.jug_1 = Jug(max(jug_volume1, jug_volume2))
        self.jug_2 = Jug(min(jug_volume1, jug_volume2))


    def _is_possible(self, target_volume: int) -> bool:
        """функция проверяет, является ли задача с заданными условиями решаемой"""

        if self.jug_1.volume < target_volume:
            raise ValueError("Целевой обьем не может превышать обьем большей емкости.")
        if target_volume < 0:
            raise ValueError("Целевой обьем не может быть меньше нуля.")

        nod = math.gcd(self.jug_1.volume, self.jug_2.volume)
        if target_volume % nod != 0:
            raise ValueError(
                "С имеющимися емкостями невозможно достичь целевого обьема."
            )
        return True


    def solve(self, target_volume: int) -> list[str]:
        """функция решает задачу переливания с 2 емкостями в открытой системе(с бесконечным источником).
        возвращает список шагов для достижения целевого обьема в одной из емкостей"""

        # проверяем возможно ли решить задачу
        self._is_possible(target_volume)
        # счетчик действий
        logi = []
        jug_1 = self.jug_1
        jug_2 = self.jug_2
        # цикл идет пока в одной из емкостей не будет достигнут целевой обьем
        while (
            jug_1.current_volume != target_volume
            and jug_2.current_volume != target_volume
        ):
            # если емкость1 пуста, наполняем
            if jug_1.is_empty():
                jug_1.fill()
                message = f"Наполняем емкость1. емкость1: {jug_1}   емкость2: {jug_2}"
                logi.append(message)

            # проверяем сразу после наполнения, на случай, если цель равна обьему емкости1
            if jug_1.current_volume == target_volume:
                break

            # если емкость2 полная, выливаем
            if jug_2.is_fill():
                jug_2.empty()
                message = f"Опустошаем емкость2. емкость1: {jug_1}   емкость2: {jug_2}"
                logi.append(message)

            # переливаем из большей емкости в меньшую
            jug_1.pour_to(jug_2)
            message = f"Переливаем жидкость. емкость1: {jug_1}   емкость2: {jug_2}"
            logi.append(message)
        # возвращает список действий для достижения целевого обьема
        return logi
