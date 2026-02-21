class SearchBase:
    def __init__(self, graph, start, goal):
        self.graph = graph
        self.start = start
        self.goal = goal

    def reconstruct_path(self, parent, node):
        path = []
        while node is not None:
            path.append(node)
            node = parent[node]
        return path[::-1]
