
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3), ('G', 7)],
    'D': [('G', 5)],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}

h = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 4,
    'E': 2,
    'F': 2,
    'G': 0
}


# 1. Greedy Best First Search
def greedy_bfs(start, goal):
    open_list = [(h[start], start, [start])]
    visited = set()

    while open_list:
        open_list.sort()
        heuristic, node, path = open_list.pop(0)

        if node == goal:
            print("Path:", path)
            print("Goal Found")
            return

        if node in visited:
            continue

        visited.add(node)
        print("Visiting:", node, "Heuristic:", heuristic)

        for child, cost in graph[node]:
            if child not in visited:
                open_list.append((h[child], child, path + [child]))

    print("Goal Not Found")


# 2. A* Search
def astar(start, goal):
    open_list = [(h[start], 0, start, [start])]
    visited = set()

    while open_list:
        open_list.sort()
        f, g, node, path = open_list.pop(0)

        if node == goal:
            print("Path:", path)
            print("Total Cost:", g)
            print("Goal Found")
            return

        if node in visited:
            continue

        visited.add(node)
        print("Visiting:", node, "g(n):", g, "h(n):", h[node], "f(n):", f)

        for child, cost in graph[node]:
            if child not in visited:
                new_g = g + cost
                new_f = new_g + h[child]

                open_list.append(
                    (new_f, new_g, child, path + [child])
                )

    print("Goal Not Found")


# Execute Both Algorithms
start = 'A'
goal = 'G'

print("\n===== GREEDY BEST FIRST SEARCH =====")
greedy_bfs(start, goal)

print("\n===== A STAR SEARCH =====")
astar(start, goal)
