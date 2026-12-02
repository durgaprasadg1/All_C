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
            raise ValueError("UCS requires non-negative edge costs.")
        graph[u].append((v, cost))
        graph[v].append((u, cost))
    return graph


def ucs(graph, src, dest):
    if src not in graph or dest not in graph:
        print("Source or destination does not exist.")
        return

    pq = [(0, src)]
    best_cost = {src: 0}
    parent = {src: None}

    while pq:
        cost, node = heapq.heappop(pq)
        if cost != best_cost.get(node):
            continue  # Ignore an outdated priority-queue entry.

        if node == dest:
            path = []
            current = node
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            print("Path:", " -> ".join(path))
            print("Total cost:", cost)
            return

        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost
            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                parent[neighbor] = node
                heapq.heappush(pq, (new_cost, neighbor))

    print("No path found.")


def main():
    graph = create_graph()
    start = input("Enter source: ").strip()
    goal = input("Enter destination: ").strip()
    ucs(graph, start, goal)


if __name__ == "__main__":
    main()
