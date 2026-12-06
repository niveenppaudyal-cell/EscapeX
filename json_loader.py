import json
import networkx as nx

def load_campus_json(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    G = nx.MultiGraph()   
    
    for name in data["nodes"]:
        G.add_node(name)

    for a, b, dist in data["edges"]:
        G.add_edge(a, b, length=dist)

    safe_nodes = data.get("safe", [])   # optional list of safe point names
    return G, safe_nodes


if __name__ == "__main__":
    G, safe_nodes = load_campus_json("data.json")
    print(len(G.nodes), "nodes,", len(G.edges), "edges")
    print("Safe points:", safe_nodes)
    print("Connected:", nx.is_connected(G))