# CS5303 – DAA Lab
# Ex. No. 4
# Implementation of Single Source Shortest Path Algorithm
# Dijkstra's Algorithm

import heapq


# ---------------------------------------------------------
# Dijkstra's Algorithm
# ---------------------------------------------------------

def dijkstra(graph, source):

    # Number of vertices
    n = len(graph)

    # Distance from source to every vertex
    dist = [float('inf')] * n

    # Previous vertex used to reconstruct path
    prev = [None] * n

    # Distance from source to itself is 0
    dist[source] = 0

    # Priority Queue
    # Format: (distance, vertex)
    pq = [(0, source)]

    # Set of visited vertices
    visited = set()


    # Continue until priority queue is empty
    while pq:

        # Get vertex with minimum distance
        d, u = heapq.heappop(pq)


        # Skip already visited vertices
        if u in visited:

            continue


        # Mark vertex as visited
        visited.add(u)


        # Check all adjacent vertices
        for v, w in graph[u]:

            # Relaxation
            if dist[u] + w < dist[v]:

                # Update shortest distance
                dist[v] = dist[u] + w

                # Store previous vertex
                prev[v] = u

                # Add updated distance to priority queue
                heapq.heappush(pq, (dist[v], v))


    return dist, prev


# ---------------------------------------------------------
# Reconstruct Shortest Path
# ---------------------------------------------------------

def reconstruct_path(prev, source, target):

    path = []

    node = target


    # Trace path backwards
    while node is not None:

        path.append(node)

        node = prev[node]


    # Reverse to get source -> target
    path.reverse()


    # Check whether path starts from source
    if path[0] == source:

        return path

    return []


# ---------------------------------------------------------
# Graph Definition
# ---------------------------------------------------------

graph = {

    0: [(1, 4), (2, 1)],

    1: [(3, 1)],

    2: [(1, 2), (3, 5)],

    3: [(4, 3)],

    4: [(5, 2)],

    5: []
}


# ---------------------------------------------------------
# Source Vertex
# ---------------------------------------------------------

source = 0


# Run Dijkstra's Algorithm
dist, prev = dijkstra(graph, source)


# ---------------------------------------------------------
# Display Results
# ---------------------------------------------------------

print(f"Shortest paths from vertex {source}:")


print(
    f'{"Vertex":>8} '
    f'{"Distance":>10} '
    f'{"Path":>30}'
)


print("-" * 55)


# Print shortest path for every vertex
for v in range(len(graph)):

    # Reconstruct path
    path = reconstruct_path(prev, source, v)


    # Convert path to string
    if path:

        path_str = " -> ".join(map(str, path))

    else:

        path_str = "No path"


    # Display INF for unreachable vertex
    if dist[v] != float('inf'):

        d = dist[v]

    else:

        d = "INF"


    print(
        f"{v:>8} "
        f"{str(d):>10} "
        f"{path_str:>30}"
    )