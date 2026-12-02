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

    print("Enter each edge as: source destination cost")
    for _ in range(m):
        u, v, cost_text = input().split()
        if u not in graph or v not in graph:
            raise ValueError("Both edge endpoints must be declared nodes.")
        cost = float(cost_text)
        graph[u].append((v, cost))
        graph[v].append((u, cost))
    return graph


def get_heuristic(graph):
    heuristic = {}
    for node in graph:
        heuristic[node] = float(input(f"Enter h({node}): "))
    return heuristic


def hill_climbing(graph, start, goal, heuristic):
    if start not in graph or goal not in graph:
        print("Source or destination does not exist.")
        return

    current = start
    visited = {current}
    path = [current]
    total_cost = 0

    while current != goal:
        # Select the unvisited neighbor with the lowest heuristic,
        # but move only if it improves on the current heuristic.
        candidates = [
            (heuristic[neighbor], neighbor, edge_cost)
            for neighbor, edge_cost in graph[current]
            if neighbor not in visited and heuristic[neighbor] < heuristic[current]
        ]

        if not candidates:
            print("Stuck at local optimum; goal not reached.")
            print("Path explored:", " -> ".join(path))
            return

        _, next_node, edge_cost = min(candidates)
        current = next_node
        visited.add(current)
        path.append(current)
        total_cost += edge_cost

    print("Goal found!")
    print("Path:", " -> ".join(path))
    print("Total cost:", total_cost)


def main():
    graph = create_graph()
    start = input("Enter source: ").strip()
    goal = input("Enter destination: ").strip()
    heuristic = get_heuristic(graph)
    hill_climbing(graph, start, goal, heuristic)


if __name__ == "__main__":
    main()
