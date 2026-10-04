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
        (-1, 0),   # Up
        (1, 0),    # Down
        (0, -1),   # Left
        (0, 1)     # Right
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

    heapq.heappush(
        priority_queue,
        (0, start)
    )

    g_cost = {
        start: 0
    }

    parent = {
        start: None
    }

    while priority_queue:

        f, current = heapq.heappop(priority_queue)

        if current == goal:

            path = []

            while current is not None:

                path.append(current)

                current = parent[current]

            path.reverse()

            return path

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

    return None


def add_dynamic_obstacle(grid, current, goal):

    x = random.randint(0, len(grid) - 1)
    y = random.randint(0, len(grid[0]) - 1)

    position = (x, y)

    if position != current and position != goal:

        grid[x][y] = "X"


def print_grid(grid, current, start, goal, path):

    path_set = set(path) if path else set()

    for i in range(len(grid)):

        row = ""

        for j in range(len(grid[0])):

            position = (i, j)

            if position == current:
                row += "U "

            elif position == start:
                row += "S "

            elif position == goal:
                row += "G "

            elif position in path_set:
                row += "* "

            else:
                row += grid[i][j] + " "

        print(row)

    print()



SIZE = 20

print("DYNAMIC UGV A* PATH FINDING")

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

    density = 0.10
    density_name = "Low"

elif choice == "2":

    density = 0.30
    density_name = "Medium"

elif choice == "3":

    density = 0.50
    density_name = "High"

else:

    print("Invalid choice")
    exit()


grid = create_grid(
    SIZE,
    density,
    start,
    goal
)


current = start

total_moves = 0
replanning_count = 0


print("\nInitial Battlefield")
print("Obstacle Density:", density_name)

path = a_star(
    grid,
    current,
    goal
)


if path is None:

    print("\nNo initial path exists.")

else:

    while current != goal:



        add_dynamic_obstacle(
            grid,
            current,
            goal
        )


        path = a_star(
            grid,
            current,
            goal
        )

        replanning_count += 1

        if path is None:

            print("\nNo path available from current position.")

            break


        if len(path) > 1:

            current = path[1]

            total_moves += 1



        print_grid(
            grid,
            current,
            start,
            goal,
            path
        )


    print("=" * 50)

    if current == goal:

        print("GOAL REACHED")

        print("Total Path Length :", total_moves)

        print("Number of Replans  :", replanning_count)

    else:

        print("UGV COULD NOT REACH THE GOAL")

        print("Moves Completed    :", total_moves)

        print("Number of Replans  :", replanning_count)