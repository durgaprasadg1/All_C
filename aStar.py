import heapq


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
        if cost < 0:
            raise ValueError("A* requires non-negative edge costs.")
        graph[u].append((v, cost))
        graph[v].append((u, cost))
    return graph


def get_heuristic(graph):
    heuristic = {}
    for node in graph:
        heuristic[node] = float(input(f"Enter h({node}): "))
    return heuristic


def a_star(graph, src, dest, heuristic):
    if src not in graph or dest not in graph:
        print("Source or destination does not exist.")
        return

    # Entries are (f = g + h, g, node). Better paths can reopen a node.
    pq = [(heuristic[src], 0, src)]
    best_g = {src: 0}
    parent = {src: None}

    while pq:
        f, g, node = heapq.heappop(pq)
        if g != best_g.get(node):
            continue

        if node == dest:
            path = []
            current = node
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            print("Path:", " -> ".join(path))
            print("Total cost:", g)
            return

        for neighbor, edge_cost in graph[node]:
            new_g = g + edge_cost
            if new_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_g
                parent[neighbor] = node
                new_f = new_g + heuristic[neighbor]
                heapq.heappush(pq, (new_f, new_g, neighbor))

    print("No path found.")


def main():
    graph = create_graph()
    start = input("Enter source: ").strip()
    goal = input("Enter destination: ").strip()
    heuristic = get_heuristic(graph)
    a_star(graph, start, goal, heuristic)


if __name__ == "__main__":
    main()
