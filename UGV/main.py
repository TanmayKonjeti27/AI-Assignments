import random
import heapq


def create_grid(size, density, start, goal):

    grid = []

    for i in range(size):
        row = []

        for j in range(size):

            if (i, j) == start or (i, j) == goal:
                row.append(".")

            elif random.random() < density:
                row.append("X")

            else:
                row.append(".")

        grid.append(row)

    return grid


def heuristic(current, goal):

    x1, y1 = current
    x2, y2 = goal

    return abs(x1 - x2) + abs(y1 - y2)


def get_neighbors(grid, current):

    x, y = current

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    neighbors = []

    for dx, dy in directions:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):

            if grid[nx][ny] != "X":
                neighbors.append((nx, ny))

    return neighbors


def a_star(grid, start, goal):

    priority_queue = []

    heapq.heappush(priority_queue, (0, start))

    g_cost = {start: 0}

    parent = {start: None}

    nodes_explored = 0

    while priority_queue:

        f, current = heapq.heappop(priority_queue)

        nodes_explored += 1

        if current == goal:

            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            return path, nodes_explored

        for neighbor in get_neighbors(grid, current):

            new_g = g_cost[current] + 1

            if neighbor not in g_cost or new_g < g_cost[neighbor]:

                g_cost[neighbor] = new_g

                h = heuristic(neighbor, goal)

                f = new_g + h

                parent[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (f, neighbor)
                )

    return None, nodes_explored


def print_grid(grid, path, start, goal):

    path_set = set(path) if path else set()

    for i in range(len(grid)):

        row = ""

        for j in range(len(grid[0])):

            if (i, j) == start:
                row += "S "

            elif (i, j) == goal:
                row += "G "

            elif (i, j) in path_set:
                row += "* "

            else:
                row += grid[i][j] + " "

        print(row)


SIZE = 20

print("UGV A* PATH FINDING")

print("\nEnter Start Position")
start_row = int(input("Start row (0-19): "))
start_col = int(input("Start column (0-19): "))

print("\nEnter Goal Position")
goal_row = int(input("Goal row (0-19): "))
goal_col = int(input("Goal column (0-19): "))

start = (start_row, start_col)
goal = (goal_row, goal_col)


print("\nSelect Obstacle Density")
print("1. Low")
print("2. Medium")
print("3. High")

choice = input("Enter your choice (1/2/3): ")


if choice == "1":

    density_name = "Low"
    density = 0.10

elif choice == "2":

    density_name = "Medium"
    density = 0.30

elif choice == "3":

    density_name = "High"
    density = 0.50

else:

    print("Invalid choice.")
    exit()


# Create battlefield
grid = create_grid(
    SIZE,
    density,
    start,
    goal
)


# Run A*
path, nodes_explored = a_star(
    grid,
    start,
    goal
)


print("\n")
print("=" * 50)
print("UGV BATTLEFIELD")
print("Obstacle Density:", density_name)
print("=" * 50)

print()

print_grid(
    grid,
    path,
    start,
    goal
)


# Results
print("\n")
print("=" * 50)
print("MEASURES OF EFFECTIVENESS")
print("=" * 50)

if path:

    path_length = len(path) - 1

    print("Path Found       : Yes")
    print("Path Length      :", path_length)
    print("Nodes Explored   :", nodes_explored)

    print("\nPath:")
    print(path)

else:

    print("Path Found       : No")
    print("Nodes Explored   :", nodes_explored)