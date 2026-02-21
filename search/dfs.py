from search.base_search import SearchBase

class DFS(SearchBase):
    def search(self):
        stack = [self.start]
        parent = {self.start: None}
        visited = set()

        while stack:
            current = stack.pop()

            if current == self.goal:
                return self.reconstruct_path(parent, current)

            if current not in visited:
                visited.add(current)
                for neighbor in self.graph.get(current, []):
                    if neighbor not in visited:
                        parent[neighbor] = current
                        stack.append(neighbor)

        return None
