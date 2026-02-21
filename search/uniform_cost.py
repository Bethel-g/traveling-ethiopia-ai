import heapq


class UniformCostSearch:
    """
    Standard Uniform Cost Search (Single Goal)
    """

    def __init__(self, graph, start, goal):
        self.graph = graph
        self.start = start
        self.goal = goal

    def search(self):
        # Priority queue: (cost, node, parent)
        pq = [(0, self.start, None)]
        visited = {}
        parent = {}

        while pq:
            cost, node, prev = heapq.heappop(pq)

            if node in visited:
                continue

            visited[node] = cost
            parent[node] = prev

            if node == self.goal:
                return self.reconstruct_path(parent, node), cost

            for neighbor, edge_cost in self.graph.get(node, {}).items():
                heapq.heappush(pq, (cost + edge_cost, neighbor, node))

        # Goal not reachable
        return None, float("inf")

    def reconstruct_path(self, parent, node):
        path = []
        while node is not None:
            path.append(node)
            node = parent[node]
        return path[::-1]


class MultiGoalUCS:
    """
    Customized Multi-Goal Uniform Cost Search
    Preserves local optimality by always visiting the nearest unvisited goal.
    """

    def __init__(self, graph, start, goals):
        self.graph = graph
        self.start = start
        self.goals = set(goals)

    def ucs(self, start, goal):
        pq = [(0, start, None)]
        visited = set()
        parent = {}

        while pq:
            cost, node, prev = heapq.heappop(pq)

            if node in visited:
                continue

            visited.add(node)
            parent[node] = prev

            if node == goal:
                return self.reconstruct_path(parent, node), cost

            for neighbor, edge_cost in self.graph.get(node, {}).items():
                heapq.heappush(pq, (cost + edge_cost, neighbor, node))

        # Goal not reachable
        return None, float("inf")

    def reconstruct_path(self, parent, node):
        path = []
        while node is not None:
            path.append(node)
            node = parent[node]
        return path[::-1]

    def search(self):
        current = self.start
        total_cost = 0
        full_path = [current]
        remaining_goals = set(self.goals)

        while remaining_goals:
            best_goal = None
            best_cost = float("inf")
            best_path = None

            for goal in remaining_goals:
                path, cost = self.ucs(current, goal)

                # ✅ Ignore unreachable goals
                if path is not None and cost < best_cost:
                    best_cost = cost
                    best_goal = goal
                    best_path = path

            # ✅ Safety check (critical for robustness)
            if best_goal is None:
                raise ValueError(
                    f"No reachable remaining goals from '{current}'. "
                    f"Remaining goals: {remaining_goals}"
                )

            total_cost += best_cost
            current = best_goal
            remaining_goals.remove(best_goal)

            # Avoid duplicating nodes
            full_path.extend(best_path[1:])

        return full_path, total_cost
