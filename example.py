from dependency_graph import DependencyGraph
from dependency_analyzer import DependencyAnalyzer

g = DependencyGraph()

# Input sample
g.add_dependency("A", "B")
g.add_dependency("A", "C")
g.add_dependency("B", "D")
g.add_dependency("C", "D")
g.add_dependency("C", "E")
g.add_dependency("E", "B")

analyzer = DependencyAnalyzer(g)

# Topological Sort
order = g.get_topological_order()
print("Топологический порядок:", order if order else "Обнаружен цикл")

# BFS
bfs_res = analyzer.find_dependencies_bfs("A")
print("BFS:", bfs_res)

# DFS
dfs_res = analyzer.find_dependencies_dfs("A")
print("DFS:", dfs_res)
