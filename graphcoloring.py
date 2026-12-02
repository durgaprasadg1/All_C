def is_safe(graph, colors, vertex, chosen_color):
    for neighbor in range(len(graph)):
        if graph[vertex][neighbor] == 1 and colors[neighbor] == chosen_color:
            return False
    return True


def graph_coloring(graph, number_of_colors, colors, vertex=0):
    if vertex == len(graph):
        return True

    for chosen_color in range(1, number_of_colors + 1):
        if is_safe(graph, colors, vertex, chosen_color):
            colors[vertex] = chosen_color
            if graph_coloring(graph, number_of_colors, colors, vertex + 1):
                return True
            colors[vertex] = 0  # Backtrack
    return False


def main():
    n = int(input("Enter number of vertices: "))
    if n <= 0:
        raise ValueError("Number of vertices must be positive.")

    graph = [[0] * n for _ in range(n)]
    m = int(input("Enter number of edges: "))
    if m < 0:
        raise ValueError("Number of edges cannot be negative.")

    print(f"Enter each edge as: u v (vertices numbered 0 to {n - 1})")
    for _ in range(m):
        u, v = map(int, input().split())
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Vertex number is out of range.")
        if u == v:
            raise ValueError("Self-loops cannot be colored in a simple graph.")
        graph[u][v] = 1
        graph[v][u] = 1  # Undirected graph

    number_of_colors = int(input("Enter number of colors: "))
    if number_of_colors <= 0:
        raise ValueError("Number of colors must be positive.")

    colors = [0] * n
    if graph_coloring(graph, number_of_colors, colors):
        print("Color assignment:")
        for vertex, color in enumerate(colors):
            print(f"Vertex {vertex} -> Color {color}")
    else:
        print("No solution exists with the given number of colors.")


if __name__ == "__main__":
    main()
