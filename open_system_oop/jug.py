class Jug:
    """класс емкость"""

    def __init__(self, volume: int) -> None:
        # максимальный обьем емкости
        self.volume = volume
        # наполненность емкости
        self.current_volume = 0

    def fill(self) -> None:
        """функция заполняет емкость из бесконечного источника"""
        self.current_volume = self.volume

    def empty(self) -> None:
        """функция опустошает емкость"""
        self.current_volume = 0

    def is_full(self) -> bool:
        """функция вернет true, если емкость наполнена"""
        return self.current_volume == self.volume

    def is_empty(self) -> bool:
        """функция вернет true, если емкость пуста"""
        return self.current_volume == 0

    def __str__(self) -> str:
        """функция переопределяет вывод емкости"""
        return f"{self.current_volume} / {self.volume} л."

    def pour_to(self, other_jug: "Jug") -> None:
        """функция переливает из данной емкости в другую столько жидкости,
        сколько нужно, до заполнения другой, либо сколько есть в данной"""
        
        # переливаем либо сколько нужно, либо сколько есть, если не хватает
        transfused = min(
            other_jug.volume - other_jug.current_volume, self.current_volume
        )

        self.current_volume -= transfused
        other_jug.current_volume += transfused