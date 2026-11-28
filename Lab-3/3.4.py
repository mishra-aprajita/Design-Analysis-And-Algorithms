def dijkstra_shortest_path_report(n, edges, source):
    # Step 1: Create adjacency list
    adj = {i: [] for i in range(1, n + 1)}

    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    # Sort neighbors for deterministic processing
    for i in range(1, n + 1):
        adj[i].sort()

    # Step 2: Initialize distances and parents
    INF = float('inf')
    dist = [INF] * (n + 1)
    parent = [None] * (n + 1)
    visited = [False] * (n + 1)

    dist[source] = 0

    # Step 3: Dijkstra's Algorithm
    for _ in range(n):

        # Find unvisited vertex with minimum distance
        u = -1

        for i in range(1, n + 1):
            if not visited[i]:
                if u == -1 or dist[i] < dist[u]:
                    u = i

        # Stop if remaining vertices are unreachable
        if u == -1 or dist[u] == INF:
            break

        visited[u] = True

        # Relax adjacent edges
        for v, w in adj[u]:
            if not visited[v] and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u

    # Step 4: Prepare output
    result = []

    result.append("Dijkstra Shortest Path Report")
    result.append(f"Vertices: {n}")
    result.append(f"Edges: {len(edges)}")
    result.append(f"Source Vertex: {source}")
    result.append("Shortest Paths")
    result.append("Vertex Distance Path")

    # Step 5: Construct shortest paths
    for i in range(1, n + 1):

        if dist[i] == INF:
            result.append(f"{i} INF None")
        else:
            path = []
            current = i

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            path_string = "->".join(map(str, path))

            result.append(f"{i} {dist[i]} {path_string}")

    # Step 6: Complexity and observation
    result.append("Complexity: O(V^2 + E)")
    result.append(
        "Observation: Dijkstra selects the nearest unvisited vertex and relaxes outgoing edges"
    )

    return result