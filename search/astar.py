import heapq

class AStar:
    def __init__(self, graph, heuristic, start, goal):
        self.graph = graph
        self.h = heuristic
        self.start = start
        self.goal = goal

    def search(self):
        pq = [(self.h[self.start], 0, self.start, None)]
        parent = {}
        cost_so_far = {}

        while pq:
            _, cost, node, prev = heapq.heappop(pq)

            if node in cost_so_far:
                continue

            parent[node] = prev
            cost_so_far[node] = cost

            if node == self.goal:
                return self.reconstruct_path(parent, node), cost

            for neighbor, edge_cost in self.graph.get(node, {}).items():
                new_cost = cost + edge_cost
                priority = new_cost + self.h.get(neighbor, 0)
                heapq.heappush(pq, (priority, new_cost, neighbor, node))

        return None, float("inf")

    def reconstruct_path(self, parent, node):
        path = []
        while node:
            path.append(node)
            node = parent[node]
        return path[::-1]
