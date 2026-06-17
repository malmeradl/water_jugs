class ClosedSystemJugSolver:

    def __init__(self, jug_volume1, jug_volume2, jug_volume3) -> None:
        # проверка обьемы кувшинов > 0
        if jug_volume1 <= 0 or jug_volume2 <= 0 or jug_volume3 <= 0:
            raise ValueError("Обьемы кувшинов должны быть > 0.")

        # отсортированный кортеж обьемов кувшинов(по убыванию)
        self.volumes = tuple(
            sorted([jug_volume1, jug_volume2, jug_volume3], reverse=True)
        )


    def _pour_to_for_graph(
        self, curr_status: tuple[int, int, int], idx_from: int, idx_to: int
    ) -> tuple[int, int, int]:
        """функция переливания для постороения графа
        принимает кортеж с текущими обьемами кувшинов,
        индекс кувшина(из которого переливают),
        индекс кувшина(в который ереливают).
        возвращает кортеж обьемов кувшинов после заданного переливания"""

        transfused = min(
            self.volumes[idx_to] - curr_status[idx_to], curr_status[idx_from]
        )

        status_after_pour = []
        for i in range(len(curr_status)):
            if i == idx_from:
                status_after_pour.append(curr_status[i] - transfused)
            elif i == idx_to:
                status_after_pour.append(curr_status[i] + transfused)
            else:
                status_after_pour.append(curr_status[i])
        return tuple(status_after_pour)


    def get_next_jug_status(self, curr_status: tuple[int, int, int]):
        """возвращает все возможные состояния кувшинов после переливания,
        принимает текущее состояние кувшинов"""
        res = set()

        for idx_from, water_from in enumerate(curr_status):
            for idx_to, water_to in enumerate(curr_status):
                # не переливает в самого себя,
                # из пустых кувшинов
                # и в полные кувшины
                if (
                    idx_from == idx_to
                    or water_from == 0
                    or water_to == self.volumes[idx_to]
                ):
                    continue
                res.add(self._pour_to_for_graph(curr_status, idx_from, idx_to))
        return res
