def create_graph():
    graph = {}
    n = int(input("Enter number of nodes: "))
    if n <= 0:
        raise ValueError("Number of nodes must be positive.")

    for _ in range(n):
        node = input("Enter node name: ").strip()
        if not node or node in graph:
            raise ValueError("Node names must be non-empty and unique.")
        graph[node] = []

    m = int(input("Enter number of edges: "))
    if m < 0:
        raise ValueError("Number of edges cannot be negative.")

    print("Enter each edge as: source destination")
    for _ in range(m):
        u, v = input().split()
        if u not in graph or v not in graph:
            raise ValueError("Both edge endpoints must be declared nodes.")
        graph[u].append(v)
        graph[v].append(u)  # Undirected graph, matching the original program.
    return graph


def dfs(graph, src, dest):
    if src not in graph or dest not in graph:
        print("Source or destination does not exist.")
        return

    stack = [src]
    visited = {src}
    parent = {src: None}
    traversal = []

    while stack:
        node = stack.pop()
        traversal.append(node)

        if node == dest:
            path = []
            current = node
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            print("DFS traversal:", " -> ".join(traversal))
            print("Path:", " -> ".join(path))
            return

        # Reverse preserves the natural input-neighbor order during stack traversal.
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                stack.append(neighbor)

    print("DFS traversal:", " -> ".join(traversal))
    print("Destination not found.")


def main():
    graph = create_graph()
    start = input("Enter source: ").strip()
    goal = input("Enter destination: ").strip()
    dfs(graph, start, goal)


if __name__ == "__main__":
    main()
