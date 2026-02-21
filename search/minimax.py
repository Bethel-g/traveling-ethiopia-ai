class MiniMax:
    def __init__(self, tree, utilities):
        self.tree = tree
        self.utilities = utilities

    def minimax(self, node, maximizing):
        if node not in self.tree:
            return self.utilities[node], node

        if maximizing:
            best_value = float("-inf")
            best_move = None
            for child in self.tree[node]:
                value, _ = self.minimax(child, False)
                if value > best_value:
                    best_value = value
                    best_move = child
            return best_value, best_move
        else:
            best_value = float("inf")
            best_move = None
            for child in self.tree[node]:
                value, _ = self.minimax(child, True)
                if value < best_value:
                    best_value = value
                    best_move = child
            return best_value, best_move
