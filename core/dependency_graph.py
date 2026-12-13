from collections import defaultdict, deque


class DependencyGraph:

    def __init__(self):

        self.graph = defaultdict(list)

    def add_edge(self, task, dependent):

        self.graph[task].append(dependent)

    def detect_cycle(self):

        visited = set()
        recursion_stack = set()

        def dfs(node):

            visited.add(node)
            recursion_stack.add(node)

            for neighbor in self.graph[node]:

                if neighbor not in visited:

                    if dfs(neighbor):
                        return True

                elif neighbor in recursion_stack:
                    return True

            recursion_stack.remove(node)

            return False

        for node in list(self.graph):

            if node not in visited:

                if dfs(node):
                    return True

        return False

    def topological_sort(self):

        indegree = defaultdict(int)

        nodes = set(self.graph.keys())

        for node, neighbors in self.graph.items():

            for neighbor in neighbors:

                nodes.add(neighbor)
                indegree[neighbor] += 1

        queue = deque(
            node for node in nodes
            if indegree[node] == 0
        )

        result = []

        while queue:

            node = queue.popleft()

            result.append(node)

            for neighbor in self.graph[node]:

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        if len(result) != len(nodes):
            return None

        return result