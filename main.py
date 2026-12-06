import networkx as nx
from json_loader import load_campus_json
from dijkstra import dijkstra

G, safe_nodes = load_campus_json("data.json")

start, end = "KU Gate", "Block 8"     
cost, path = dijkstra(G, start, end)
nx_cost = nx.shortest_path_length(G, start, end, weight="length")

print("Route:", " -> ".join(path))
print("Distance:", cost, "m")
print("Matches NetworkX:", abs(cost - nx_cost) < 0.01)