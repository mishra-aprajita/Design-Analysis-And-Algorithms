def represent_graph_matrix_list(n, edges):
    # Create an n x n adjacency matrix
    matrix = [[0 for _ in range(n)] for _ in range(n)]

    # Create adjacency list
    adj_list = {i: [] for i in range(1, n + 1)}

    # Insert edges (Undirected Graph)
    for u, v in edges:
        matrix[u - 1][v - 1] = 1
        matrix[v - 1][u - 1] = 1

        adj_list[u].append(v)
        adj_list[v].append(u)

    # Sort adjacency list
    for i in range(1, n + 1):
        adj_list[i].sort()

    # Calculate space requirements
    matrix_space = n * n
    list_space = n + 2 * len(edges)

    # Maximum possible edges
    max_edges = n * (n - 1) // 2

    # Classify graph
    if len(edges) <= max_edges / 2:
        graph_type = "Sparse"
        recommended = "Adjacency List"
        observation = "Adjacency List is space efficient for sparse graphs"
    else:
        graph_type = "Dense"
        recommended = "Adjacency Matrix"
        observation = "Adjacency Matrix is suitable for dense graphs"

    # Prepare output
    result = []

    result.append("Graph Representation Report")
    result.append(f"Vertices: {n}")
    result.append(f"Edges: {len(edges)}")

    result.append("Adjacency Matrix")

    for row in matrix:
        result.append(" ".join(map(str, row)))

    result.append("Adjacency List")

    for i in range(1, n + 1):
        if adj_list[i]:
            result.append(f"{i}: " + " ".join(map(str, adj_list[i])))
        else:
            result.append(f"{i}: None")

    result.append("Space Comparison")
    result.append(f"Matrix Space Units: {matrix_space}")
    result.append(f"List Space Units: {list_space}")
    result.append(f"Graph Type: {graph_type}")
    result.append(f"Recommended Representation: {recommended}")
    result.append(f"Observation: {observation}")

    return result