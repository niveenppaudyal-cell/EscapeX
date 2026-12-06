Escape X: Campus Shortest-Path 

Escape X finds the shortest walking route between two places on a campus using Dijkstra's algorithm. It is then extended to emergency planning: finding the quickest path from any location to the nearest safe point, even when some routes are blocked.

Semester project, Kathmandu University campus map (hand-measured data).

Abstract

Finding the shortest path between two points is a fundamental problem in graph theory, with applications in navigation, logistics, and network design. This project implements Dijkstra's algorithm to determine the shortest route between a source and a destination within a weighted graph, where nodes represent locations and edges represent the distances between them. The system takes a user-defined start and end point, computes the path with the minimum total cost, and presents the route clearly.

Beyond standard route finding, the project extends the same approach to emergency route planning, such as identifying a quick and safe escape path from a given location to the nearest safe point when normal routes are unavailable or blocked.

Keywords: Evacuation Planning, Dijkstra's Algorithm, Graph Theory, Shortest Path, Campus Safety

Features
Feature	Status
Campus map stored as a weighted graph (JSON)	Done
Dijkstra's algorithm with path reconstruction	Done
Verification against NetworkX	Done
Nearest safe point from any location	Planned
Blocked routes and automatic rerouting	Planned
Visual map with highlighted route	Planned
Interactive user input (choose start and end)	Planned
How it works
Nodes are places on campus: gates, buildings, junctions, and assembly points.
Edges are walkable paths between two places. Each edge has a weight: the walking distance in meters, measured by hand.
Paths are treated as two-way.
Dijkstra's algorithm uses a priority queue (heapq) to repeatedly expand the closest unvisited node. It stores the best known distance to each node and the previous node on that route, so the full path can be rebuilt once the destination is reached.
Safe points are nodes marked as escape destinations (gates, open grounds, assembly points). For emergency routing, Dijkstra runs from the user's location and the closest safe point is chosen.

Time complexity: O((V + E) log V) with a binary heap.