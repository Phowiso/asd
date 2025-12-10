from collections import defaultdict

class DependencyGraph:
    def __init__(self):
        self.graph = defaultdict(list)
        self.nodes = set()

    def add_component(self, name: str):
        self.nodes.add(name)

    def add_dependency(self, component: str, dependency: str):
        self.graph[component].append(dependency)
        self.nodes.add(component)
        self.nodes.add(dependency)

    def get_topological_order(self):
        visited = {node: 0 for node in self.nodes}
        order = []

        def dfs(node):
            if visited[node] == 1:
                return False
            if visited[node] == 2:
                return True

            visited[node] = 1
            for neigh in self.graph[node]:
                if not dfs(neigh):
                    return False
            visited[node] = 2
            order.append(node)
            return True

        for node in self.nodes:
            if visited[node] == 0 and not dfs(node):
                return None

        return order[::-1]
