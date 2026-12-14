
import json
from math import radians, sin, cos, asin, sqrt
import networkx as nx


def haversine(lat1, lng1, lat2, lng2):
    """Distance in meters between two GPS points."""
    r = 6371000
    p1, p2 = radians(lat1), radians(lat2)
    dp, dl = p2 - p1, radians(lng2 - lng1)

    h = sin(dp / 2) ** 2 + cos(p1) * cos(p2) * sin(dl / 2) ** 2

    return 2 * r * asin(sqrt(h))


def load_campus_json(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    G = nx.MultiGraph()

    for name, pos in data["nodes"].items():
        G.add_node(name, lat=pos["lat"], lng=pos["lng"])

    for e in data["edges"]:
        a, b = e["a"], e["b"]

        geometry = e.get("geometry") or [
            [G.nodes[a]["lat"], G.nodes[a]["lng"]],
            [G.nodes[b]["lat"], G.nodes[b]["lng"]],
        ]

        length = e.get("length")

        if length is None:   # fall back to measured-from-GPS length
            length = sum(
                haversine(*p, *q)
                for p, q in zip(geometry, geometry[1:])
            )

        G.add_edge(a, b, length=length, geometry=geometry, a=a)

    return G, data.get("safe", [])


def nearest_node(G, lat, lng):
    """Snap a GPS position to the closest graph node -> (name, distance_m)."""

    return min(
        (
            (n, haversine(lat, lng, d["lat"], d["lng"]))
            for n, d in G.nodes(data=True)
        ),
        key=lambda t: t[1],
    )
