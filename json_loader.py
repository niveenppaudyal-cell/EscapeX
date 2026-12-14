import json
from math import asin, cos, radians, sin, sqrt

import networkx as nx


def load_campus_json(path):
    """Load campus nodes and roads into a weighted, undirected multigraph."""
    with open(path, encoding="utf-8") as file:
        campus = json.load(file)

    G = nx.MultiGraph()
    node_data = campus["nodes"]
    for name, data in node_data.items():
        G.add_node(
            name,
            lat=data["lat"],
            lng=data["lng"],
            safe=bool(data.get("safe", False)),
        )

    for edge in campus["edges"]:
        a = edge["a"]
        b = edge["b"]
        geometry = edge.get("geometry")
        if geometry is None:
            geometry = [
                [node_data[a]["lat"], node_data[a]["lng"]],
                [node_data[b]["lat"], node_data[b]["lng"]],
            ]
        G.add_edge(
            a,
            b,
            a=a,
            b=b,
            length=edge["length"],
            geometry=geometry,
        )

    safe_nodes = {name for name, data in G.nodes(data=True) if data["safe"]}
    return G, safe_nodes


def nearest_node(G, lat, lng):
    """Return the closest graph node and the distance to it in meters."""
    def distance_m(node):
        node_lat = radians(node["lat"])
        target_lat = radians(lat)
        delta_lat = target_lat - node_lat
        delta_lng = radians(lng - node["lng"])
        haversine = (
            sin(delta_lat / 2) ** 2
            + cos(node_lat) * cos(target_lat) * sin(delta_lng / 2) ** 2
        )
        return 6_371_000 * 2 * asin(sqrt(haversine))

    name, data = min(G.nodes(data=True), key=lambda node: distance_m(node[1]))
    return name, distance_m(data)
