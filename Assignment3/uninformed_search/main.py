
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

weighted_graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3), ('G', 7)],
    'D': [('G', 5)],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}


# 1. Breadth First Search
def bfs(start, goal):
    queue = deque([start])
    visited = []

    while queue:
        node = queue.popleft()

        if node in visited:
            continue

        print(node, end=" ")
        visited.append(node)

        if node == goal:
            print("\nGoal Found")
            return

        for child in graph[node]:
            if child not in visited:
                queue.append(child)

    print("\nGoal Not Found")


# 2. Depth First Search
def dfs(start, goal):
    stack = [start]
    visited = []

    while stack:
        node = stack.pop()

        if node in visited:
            continue

        print(node, end=" ")
        visited.append(node)

        if node == goal:
            print("\nGoal Found")
            return

        for child in reversed(graph[node]):
            if child not in visited:
                stack.append(child)

    print("\nGoal Not Found")


# 3. Uniform Cost Search
def ucs(start, goal):
    queue = [(0, start, [start])]
    best_cost = {start: 0}

    while queue:
        queue.sort(key=lambda x: x[0])
        cost, node, path = queue.pop(0)

        if cost > best_cost.get(node, float('inf')):
            continue

        print("Visiting:", node, "Cost:", cost)

        if node == goal:
            print("Path:", path)
            print("Total Cost:", cost)
            return

        for child, weight in weighted_graph[node]:
            new_cost = cost + weight

            if new_cost < best_cost.get(child, float('inf')):
                best_cost[child] = new_cost
                queue.append((new_cost, child, path + [child]))

    print("Goal Not Found")


# 4. Depth Limited Search
def dls(node, goal, limit):
    print(node, end=" ")

    if node == goal:
        return True

    if limit == 0:
        return False

    for child in graph[node]:
        if dls(child, goal, limit - 1):
            return True

    return False


# 5. Iterative Deepening DFS
def iddfs(start, goal, max_depth):
    for depth in range(max_depth + 1):
        print("\nDepth:", depth)

        if dls(start, goal, depth):
            print("\nGoal Found")
            return

    print("\nGoal Not Found")


# 6. Bidirectional Search
def bidirectional(start, goal):
    if start == goal:
        print("Start and Goal are same")
        return

    q1 = deque([start])
    q2 = deque([goal])

    visited1 = {start}
    visited2 = {goal}

    while q1 and q2:
        node1 = q1.popleft()

        if node1 in visited2:
            print("Searches Meet At:", node1)
            return

        for child in graph[node1]:
            if child not in visited1:
                visited1.add(child)
                q1.append(child)

        node2 = q2.popleft()

        if node2 in visited1:
            print("Searches Meet At:", node2)
            return

        for child in graph[node2]:
            if child not in visited2:
                visited2.add(child)
                q2.append(child)

    print("Goal Not Found")


# Execute All Algorithms
start = 'A'
goal = 'G'

print("\n1. BREADTH FIRST SEARCH")
bfs(start, goal)

print("\n2. DEPTH FIRST SEARCH")
dfs(start, goal)

print("\n3. UNIFORM COST SEARCH")
ucs(start, goal)

print("\n4. DEPTH LIMITED SEARCH")
dls(start, goal, 2)
print("\nGoal Found")

print("\n5. ITERATIVE DEEPENING DFS")
iddfs(start, goal, 3)

print("\n6. BIDIRECTIONAL SEARCH")
bidirectional(start, goal)
