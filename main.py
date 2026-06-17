from open_system_oop.open_system import OpenSystemJugSolver
from closed_system_graph.closed_system import ClosedSystemJugSolver

# o = OpenSystemJugSolver(7, 8)
# u = o.solve(4)

# print(*u, sep="\n")
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

closed_sys = ClosedSystemJugSolver(7, 4, 2)
# заполнена только первая(большая) емкость
start_state = (closed_sys.volumes[0], 0, 0)
# множество, чтобы избежать повторений
history = set()
history.add(start_state)
# создаем очередь для последовательного разбора точек
queue_jug_state = deque()
# добавляем начальное состояние
queue_jug_state.append(start_state)

# граф(направленный, тк переливания необратимы)
G = nx.DiGraph()


while queue_jug_state:
    #берем первую точку в очереди, удаляем ее оттуда
    node = queue_jug_state.popleft()
    #считаем все возможные переливания для нее
    next_nods = closed_sys.get_next_jug_status(node)
    

    for i in next_nods:
        if i not in history:
            print(node,i)
            
            queue_jug_state.append(i) 
            G.add_node(start_state)   
            G.add_edge(node,i) 
    history.add(node)

    


nx.draw(G, with_labels=True)
plt.show()
