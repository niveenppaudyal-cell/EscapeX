from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

from dijkstra import dijkstra, edge_key, nearest_safe
from json_loader import load_campus_json, nearest_node


ROOT = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=str(ROOT / "static"))
G, SAFE = load_campus_json(ROOT / "data.json")
BLOCKED = set()


def segment(u, v):
    """Return the shortest road geometry oriented in the direction of travel."""
    data = min(G[u][v].values(), key=lambda edge: edge["length"])
    geometry = data["geometry"]
    return geometry if data["a"] == u else geometry[::-1]


@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/graph")
def graph():
    edges = [
        {
            "a": a,
            "b": b,
            "length": data["length"],
            "geometry": data["geometry"],
            "blocked": edge_key(a, b) in BLOCKED,
        }
        for a, b, data in G.edges(data=True)
    ]
    nodes = [
        {
            "name": name,
            "lat": data["lat"],
            "lng": data["lng"],
            "safe": name in SAFE,
        }
        for name, data in G.nodes(data=True)
    ]
    return jsonify(nodes=nodes, edges=edges)


@app.post("/api/block")
def toggle_block():
    data = request.get_json()
    key = edge_key(data["a"], data["b"])
    BLOCKED.symmetric_difference_update({key})
    return jsonify(blocked=key in BLOCKED)


@app.get("/api/route")
def route():
    """Return a route from GPS coordinates or a named node to a node or SAFE."""
    snapped_m = 0
    if "lat" in request.args:
        start, snapped_m = nearest_node(
            G, float(request.args["lat"]), float(request.args["lng"])
        )
    else:
        start = request.args["from"]

    destination = request.args.get("to", "SAFE")
    if destination == "SAFE":
        cost, path = nearest_safe(G, start, SAFE, BLOCKED)
    else:
        cost, path = dijkstra(G, start, destination, BLOCKED)

    if not path:
        return jsonify(error="No route available (roads blocked?)"), 404

    geometry = [
        point
        for u, v in zip(path, path[1:])
        for point in segment(u, v)
    ]
    return jsonify(
        start=start,
        snapped_m=round(snapped_m),
        cost=cost,
        path=path,
        geometry=geometry,
    )


if __name__ == "__main__":
    app.run(debug=True)
