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

    print("Enter each edge as: source destination")
    for _ in range(m):
        u, v = input().split()
        if u not in graph or v not in graph:
            raise ValueError("Both edge endpoints must be declared nodes.")
        graph[u].append(v)
        graph[v].append(u)
    return graph


def get_heuristic(graph):
    heuristic = {}
    for node in graph:
        heuristic[node] = float(input(f"Enter h({node}): "))
    return heuristic


def greedy_best_first_search(graph, src, dest, heuristic):
    if src not in graph or dest not in graph:
        print("Source or destination does not exist.")
        return

    pq = [(heuristic[src], src)]
    visited = set()
    parent = {src: None}

    while pq:
        _, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)

        if node == dest:
            path = []
            current = node
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            print("Path:", " -> ".join(path))
            print("Note: Greedy Best-First Search does not guarantee the shortest path.")
            return

        for neighbor in graph[node]:
            if neighbor not in visited and neighbor not in parent:
                parent[neighbor] = node
                heapq.heappush(pq, (heuristic[neighbor], neighbor))

    print("No path found.")


def main():
    graph = create_graph()
    start = input("Enter source: ").strip()
    goal = input("Enter destination: ").strip()
    heuristic = get_heuristic(graph)
    greedy_best_first_search(graph, start, goal, heuristic)


if __name__ == "__main__":
    main()
