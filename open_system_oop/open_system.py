import math

from open_system_oop.jug import Jug


class OpenSystemJugSolver:
    """класс решает задачу с открытой системой(бесконечным источником) и 2 емкостями симуляцией"""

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
        # записываем действия
        instruction = []

        # цикл идет пока в одной из емкостей не будет достигнут целевой обьем
        while (
            self.jug_1.current_volume != target_volume
            and self.jug_2.current_volume != target_volume
        ):
            # если емкость1 пуста, наполняем
            if self.jug_1.is_empty():
                self.jug_1.fill()
                message = f"Наполняем емкость1. емкость1: {self.jug_1}   емкость2: {self.jug_2}"
                instruction.append(message)

            # проверяем сразу после наполнения, на случай, если цель равна обьему емкости1
            if self.jug_1.current_volume == target_volume:
                break

            # если емкость2 полная, выливаем
            if self.jug_2.is_full():
                self.jug_2.empty()
                message = f"Опустошаем емкость2. емкость1: {self.jug_1}   емкость2: {self.jug_2}"
                instruction.append(message)

            # переливаем из большей емкости в меньшую
            self.jug_1.pour_to(self.jug_2)
            message = f"Переливаем жидкость. емкость1: {self.jug_1}   емкость2: {self.jug_2}"
            instruction.append(message)
        # возвращает список действий для достижения целевого обьема
        return instruction
