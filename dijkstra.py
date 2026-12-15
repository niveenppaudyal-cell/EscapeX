import heapq


def edge_key(a, b):
    """Order-independent id for a road between two nodes."""
    return frozenset((a, b))


def dijkstra(G, source, target, blocked=frozenset()):
    """Return (total_cost, path). Roads whose edge_key is in `blocked` are skipped."""
    dist = {source: 0}
    prev = {}
    pq = [(0, source)]
    visited = set()

    while pq:
        d, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        if u == target:
            break

        for v in G[u]:
            if edge_key(u, v) in blocked:
                continue
            w = min(data["length"] for data in G[u][v].values())
            new_d = d + w
            if new_d < dist.get(v, float("inf")):
                dist[v] = new_d
                prev[v] = u
                heapq.heappush(pq, (new_d, v))

    if target not in dist:
        return float("inf"), []

    path = [target]
    while path[-1] != source:
        path.append(prev[path[-1]])
    path.reverse()
    return dist[target], path


def nearest_safe(G, source, safe_nodes, blocked=frozenset()):
    """Best (cost, path) from source to any safe node, avoiding blocked roads."""
    best = (float("inf"), [])
    for s in safe_nodes:
        result = dijkstra(G, source, s, blocked)
        if result[0] < best[0]:
            best = result
    return best

##"https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"