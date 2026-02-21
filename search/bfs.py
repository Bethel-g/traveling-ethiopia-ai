from collections import deque
from search.base_search import SearchBase

class BFS(SearchBase):
    def search(self):
        queue = deque([self.start])
        parent = {self.start: None}
        visited = set([self.start])

        while queue:
            current = queue.popleft()

            if current == self.goal:
                return self.reconstruct_path(parent, current)

            for neighbor in self.graph.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)

        return None
