from collections import deque

class DependencyAnalyzer:
    def __init__(self, graph):
        self.graph = graph

    def find_dependencies_bfs(self, start):
        visited = set()
        queue = deque([start])
        levels = []

        while queue:
            level_size = len(queue)
            level = []
            for _ in range(level_size):
                node = queue.popleft()
                for dep in self.graph.graph.get(node, []):
                    if dep not in visited:
                        visited.add(dep)
                        level.append(dep)
                        queue.append(dep)
            if level:
                levels.append(level)
        return levels

    def find_dependencies_dfs(self, start):
        visited = set()

        def dfs(node):
            for dep in self.graph.graph.get(node, []):
                if dep not in visited:
                    visited.add(dep)
                    dfs(dep)

        dfs(start)
        return visited
