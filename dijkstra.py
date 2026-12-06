import heapq

def dijkstra(G, source, target):
    """Return (total_cost, path) from source to target using edge 'length'."""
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
            w = min(data["length"] for data in G[u][v].values())
            new_d = d + w
            if new_d < dist.get(v, float("inf")):
                dist[v] = new_d
                prev[v] = u
                heapq.heappush(pq, (new_d, v))

    if target not in dist:
        return float("inf"), []   # no route exists

    path = [target]
    while path[-1] != source:
        path.append(prev[path[-1]])
    path.reverse()
    return dist[target], path