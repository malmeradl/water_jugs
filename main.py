from closed_system_graph.closed_system import ClosedSystemJugSolver
from open_system_oop.open_system import OpenSystemJugSolver


def run_closed_system_demo():
    print("=== ДЕМОНСТРАЦИЯ: ЗАКРЫТАЯ СИСТЕМА (3 КУВШИНА, ГРАФ + BFS) ===")
    
    # Инициализируем систему кувшинами объемом 7, 5 и 3 литра
    # Логика класса автоматически отсортирует их по убыванию
    solver = ClosedSystemJugSolver(3, 7, 5)
    target = 4

    print(f"Задача: получить {target} л. в кувшинах с объёмами {solver.volumes}")
    
    # Если хочешь увидеть всплывающее окно с графом, 
    # измени вызов на: solver.get_solve_str(target, visualize=True)
    instructions = solver.get_solve_str(target)
    print(*instructions, sep="\n")


def run_open_system_demo():
    print("\n=== ДЕМОНСТРАЦИЯ: ОТКРЫТАЯ СИСТЕМА (2 КУВШИНА + ИСТОЧНИК) ===")
    
    # Создаем решатель для кувшинов 5 и 4 литра
    open_solver = OpenSystemJugSolver(5, 4)
    target = 3

    print(f"Задача: получить {target} л. с помощью кувшинов {open_solver.jug_1.volume}л и {open_solver.jug_2.volume}л")
    instructions = open_solver.solve(target)
    print(*instructions, sep="\n")


if __name__ == "__main__":
    run_closed_system_demo()
    run_open_system_demo()