from data.figure1_graph import ethiopia_graph
from data.figure2_graph import ethiopia_cost_graph
from data.figure3_graph import heuristic

from search.bfs import BFS
from search.dfs import DFS
from search.uniform_cost import MultiGoalUCS
from search.uniform_cost import UniformCostSearch
from search.astar import AStar

from data.figure4_game import game_tree, utilities
from search.minimax import MiniMax

mm = MiniMax(game_tree, utilities)
value, move = mm.minimax("Addis Ababa", True)


print("BFS:")
print(BFS(ethiopia_graph, "Addis Ababa", "Jimma").search())

print("\nDFS:")
print(DFS(ethiopia_graph, "Addis Ababa", "Jimma").search())

print("\nUCS:")
ucs = UniformCostSearch(ethiopia_cost_graph, "Addis Ababa", "Hawassa")
print(ucs.search())

print("\nA*:")
astar = AStar(ethiopia_cost_graph, heuristic, "Addis Ababa", "Hawassa")
print(astar.search())
goals = ["Axum", "Gondar", "Lalibela", "Babile", "Jimma", "Bale", "Sof Oumer", "Arba Minch"]

mgucs = MultiGoalUCS(ethiopia_cost_graph, "Addis Ababa", goals)
path, cost = mgucs.search()

print("\nMulti-Goal UCS:")
print("Path:", path)
print("Total Cost:", cost)

print("\nMiniMax Decision:")
print("Best Destination:", move)
print("Expected Coffee Quality:", value)