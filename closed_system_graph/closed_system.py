from collections import deque
from math import gcd
import matplotlib.pyplot as plt
import networkx as nx


class ClosedSystemJugSolver:
    def __init__(self, jug_volume1: int, jug_volume2: int, jug_volume3: int) -> None:
        # проверка объёмы кувшинов > 0
        if jug_volume1 <= 0 or jug_volume2 <= 0 or jug_volume3 <= 0:
            raise ValueError("Объёмы кувшинов должны быть больше 0.")

        # Сортируем объёмы по убыванию, чтобы индекс 0 всегда был самым большим
        self.volumes = tuple(
            sorted([jug_volume1, jug_volume2, jug_volume3], reverse=True)
        )


    def _pour_to_for_graph(
        self, current_state: tuple[int, int, int], idx_from: int, idx_to: int
    ) -> tuple[int, int, int]:
        """
        Выполняет одно переливание и возвращает новое состояние системы.
        :param current_state: текущее состояние (объёмы в трёх кувшинах)
        :param idx_from: индекс кувшина, из которого переливаем
        :param idx_to: индекс кувшина, в который переливаем
        :return: новое состояние после переливания
        """
        # Сколько можно перелить: минимум из того, что есть, и того, сколько свободно
        transferred_amount = min(
            self.volumes[idx_to] - current_state[idx_to], current_state[idx_from]
        )

        new_state = list(current_state)
        new_state[idx_from] -= transferred_amount
        new_state[idx_to] += transferred_amount

        return tuple(new_state)


    def get_next_jug_status(
        self, current_state: tuple[int, int, int]
    ) -> set[tuple[int, int, int]]:
        """
        Генерирует все возможные следующие состояния из текущего.
        Переливания происходят между любыми двумя разными кувшинами,
        если есть что переливать и куда переливать.
        """
        next_states = set()

        for idx_from, amount_from in enumerate(current_state):
            for idx_to, amount_to in enumerate(current_state):
                # Пропускаем: переливание в себя, из пустого, в полный
                if (
                    idx_from == idx_to
                    or amount_from == 0
                    or amount_to == self.volumes[idx_to]
                ):
                    continue

                next_state = self._pour_to_for_graph(current_state, idx_from, idx_to)
                next_states.add(next_state)

        return next_states


    def _is_possible(self, required_volume: int) -> bool:
        """
        Проверяет, достижим ли целевой объём с данными ёмкостями.
        Использует НОД: целевой объём должен быть кратен НОД всех ёмкостей.
        Также проверяем, что он не больше самой большой ёмкости.
        """
        if self.volumes[0] < required_volume:
            raise ValueError(
                "Целевой объём не может превышать объём наибольшей ёмкости."
            )
        if required_volume < 0:
            raise ValueError("Целевой объём не может быть отрицательным.")

        common_divisor = gcd(*self.volumes)
        if required_volume % common_divisor != 0:
            raise ValueError(
                "С имеющимися ёмкостями невозможно достичь целевого объёма."
            )
        return True


    def get_solve(
        self, required_volume: int, visualize=False
    ) -> list[tuple[int, int, int]]:
        """
        Находит кратчайший путь к целевому объёму с помощью BFS.
        Возвращает список состояний (кортежей) от старта до цели.
        """
        self._is_possible(required_volume)

        # заполнена только первая(большая) емкость
        start_state = (self.volumes[0], 0, 0)

        # множество, чтобы избежать повторений
        visited = set()
        # создаем очередь для последовательного разбора точек
        queue = deque()
        # добавляем начальное состояние
        queue.append(start_state)
        # граф(направленный, тк переливания необратимы)
        G = nx.DiGraph()
        # добавляем первую точку в граф
        G.add_node(start_state)
        # добавляем первую точку в историю(чтобы не ставить в очередь повторно)
        visited.add(start_state)
        # точка с искомым обьемом(первая, которая попадется)
        final_node = None

        #пока в очереди есть элементы
        while queue:
            # берём первую точку из очереди и удаляем её оттуда (BFS: обрабатываем по порядку)
            node = queue.popleft()

            # получаем все возможные следующие состояния для текущего состояния
            next_nodes = self.get_next_jug_status(node)

            # перебираем все возможные следующие состояния
            for next_node in next_nodes:
                # если это состояние ещё не посещали — обрабатываем его
                if next_node not in visited:
                    # добавляем ребро в графе: из текущего состояния в следующее
                    G.add_edge(node, next_node)

                    # если в этом состоянии есть кувшин с целевым объёмом — мы нашли решение
                    if required_volume in next_node:
                        #записываем состояние с искомым обьемом, чтобы из него построить обратный путь
                        final_node = next_node
                        break

                    # иначе ставим состояние в очередь для дальнейшей обработки
                    queue.append(next_node)
                    # и сразу помечаем как посещённое, чтобы не добавить повторно
                    visited.add(next_node)

            # если решение уже найдено — нет смысла продолжать обход, выходим из цикла
            if final_node:
                break
        #если, обработав все возмождные состояния, искомый обьем не найден, кидаем ошибку
        if not final_node:
            raise ValueError("Путь не найден")

        #при необходимости граф можно вывести
        if visualize:
            nx.draw(G, with_labels=True)
            plt.show()

        # восстановление пути от конца к началу
        path = [final_node]
        predecessor = final_node

        # пока у узла есть предок, идём назад по графу
        while predecessors := G.pred.get(predecessor):
            predecessor = list(predecessors)[0]
            path.append(predecessor)

        return list(reversed(path))


    def get_solve_str(self, required_volume: int, visualize=False) -> list[str]:
        """
        Возвращает инструкцию по шагам.
        Каждый шаг содержит описание переливания и итоговое состояние.
        Состояния оставлены в скобках для наглядности — так удобнее проверять.
        """
        solve_path = self.get_solve(required_volume, visualize)

        # Если путь пустой или только старт, инструкций нет
        if len(solve_path) < 2:
            return []  

        instruction = []
        first_msg = f"Начальное состояние {solve_path[0]}, целевой обьем - {required_volume}"
        instruction.append(first_msg)

        for i in range(1, len(solve_path)):
            prev_state = solve_path[i - 1]
            curr_state = solve_path[i]

            from_idx = -1
            to_idx = -1

            # Ищем, где убавилось (откуда лили) и где прибавилось (куда лили)
            for idx in range(3):
                diff = curr_state[idx] - prev_state[idx]
                if diff < 0:
                    from_idx = idx
                elif diff > 0:
                    to_idx = idx

            #если количество жидкости в кувшинах изменилось
            if from_idx != -1 and to_idx != -1:
                msg = (
                    f"Переливаем из емкости на {self.volumes[from_idx]} л "
                    f"в емкость на {self.volumes[to_idx]} л: {solve_path[i]}"
                )
                instruction.append(msg)

        return instruction
