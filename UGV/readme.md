# UGV A* Path-Finding Agent

## 1. Introduction

This project implements an A* (A-Star) search algorithm to help an **Unmanned Ground Vehicle (UGV)** find the shortest path from a user-specified start position to a user-specified goal position on a grid-based battlefield.

The battlefield contains obstacles whose locations are known **a-priori**. The obstacles are generated randomly according to the density selected by the user.

The UGV must:

- Start from the user-specified position.
- Reach the user-specified goal.
- Avoid all known obstacles.
- Find the shortest possible path.
- Display the battlefield and the calculated path.
- Report measures of effectiveness.



## 2. Problem Statement

An Unmanned Ground Vehicle (UGV) needs to navigate through a small battlefield represented as a grid.

The battlefield contains obstacles that are known before navigation begins. The obstacle density can be selected as:

- Low
- Medium
- High

The objective is to design an algorithm that finds the shortest path from the given start position to the given goal position while avoiding all obstacles.



## 3. Algorithm Used

### A* Search Algorithm

The project uses the A* search algorithm.

A* combines:

- The actual cost from the start node to the current node.
- An estimated cost from the current node to the goal.

The evaluation function is:


f(n) = g(n) + h(n)


where:

- g(n) = actual cost from the start to the current cell.
- h(n) = estimated cost from the current cell to the goal.
- f(n) = estimated total cost of the path.



## 4. Heuristic Function

The project uses **Manhattan distance** as the heuristic because the UGV moves only in four directions:

- Up
- Down
- Left
- Right

The Manhattan distance is:

h(n) = |x_1-x_2| + |y_1-y_2|

where:

- (x1, y1) = current cell
- (x2, y2) = goal cell



## 5. State Representation

Each cell in the battlefield represents a **state**.

For example:


(0,0)  (0,1)  (0,2)
(1,0)  (1,1)  (1,2)
(2,0)  (2,1)  (2,2)


If the UGV is currently at (0,0), its possible movements are:


        Up
         ↑
         |
Left ← (0,0) → Right
         |
         ↓
       Down


Cells outside the grid and cells containing obstacles cannot be selected.



## 6. Battlefield Representation

The battlefield is represented using characters:

| Symbol | Meaning |
|||
| S | Start position |
| G | Goal position |
| X | Obstacle |
| . | Free cell |
| * | Path found by A* |

Example:


S * . X . .
. * . X . .
. * * * * .
X X X . * .
. . . . * G




## 7. Obstacle Density

The user can select one of three obstacle densities.

| Choice | Density | Description |
||:||
| Low | 10% | Fewer obstacles |
| Medium | 30% | Moderate number of obstacles |
| High | 50% | More obstacles |

The obstacles are generated randomly.

The start and goal positions are always kept free of obstacles.



## 8. User Input

The user provides:

### Start position

Example:


Start row: 0
Start column: 0


### Goal position

Example:


Goal row: 10
Goal column: 15


### Obstacle density

The user selects:


1. Low
2. Medium
3. High


For example:


Enter your choice (1/2/3): 2


This selects **Medium Density**.



## 9. A* Working

The A* algorithm follows these steps:

1. Start at the user-defined start cell.
2. Generate all possible neighboring cells.
3. Remove cells that are:
   - Outside the grid.
   - Obstacles.
4. Calculate the actual cost g(n).
5. Calculate the heuristic cost h(n).
6. Calculate:


f(n) = g(n) + h(n)


7. Select the cell with the smallest f(n).
8. Continue searching until the goal is reached.
9. Trace the parent cells backward to reconstruct the path.
10. Display the final path.



## 10. Measures of Effectiveness

The project measures the performance of the UGV path-finding algorithm using:

### Path Found

Indicates whether a valid path from start to goal exists.


Path Found: Yes

or

Path Found: No


### Path Length

The total number of movements required to reach the goal.

For example:


Path Length: 25


Since each movement has a cost of 1:


{Path Length} = {Number of moves}


### Nodes Explored

The number of grid cells examined by A* during the search.

Example:


Nodes Explored: 143


A lower number of explored nodes generally means the search examined fewer states, while path length measures the resulting route itself.



## 11. Example Output


UGV A* PATH FINDING

Enter Start Position
Start row (0-19): 0
Start column (0-19): 0

Enter Goal Position
Goal row (0-19): 10
Goal column (0-19): 15

Select Obstacle Density
1. Low
2. Medium
3. High

Enter your choice (1/2/3): 2


Example battlefield:


S * . X . . . .
X * . X . X . .
. * * * . X . .
. X X * * * . .
. . . . X * * .
. X X . . . * .
. . . . X . * .
. X . . . . * .
. . . X . . * *
. . . . . X . *
. . . . . . . G


Example results:


MEASURES OF EFFECTIVENESS

Path Found       : Yes
Path Length      : 25
Nodes Explored   : 87




## 12. Technologies Used

- **Python**
- heapq — Priority Queue
- random — Random obstacle generation

No external dataset is required because the battlefield and obstacles are generated programmatically.



## 13. Project Flow


Start
  ↓
User enters Start Position
  ↓
User enters Goal Position
  ↓
User selects Obstacle Density
  ↓
Generate Battlefield
  ↓
Generate Known Obstacles
  ↓
Run A* Algorithm
  ↓
Check Valid Neighboring Cells
  ↓
Calculate g(n), h(n), and f(n)
  ↓
Select Lowest f(n)
  ↓
Reach Goal?
  ↓
Trace Shortest Path
  ↓
Display Battlefield and Path
  ↓
Display Measures of Effectiveness
  ↓
End




## 14. Conclusion

The project demonstrates how the **A\*** search algorithm can be used for UGV navigation in a grid-based environment.

The obstacles are known before the search begins, allowing the algorithm to avoid blocked cells. A* uses the actual path cost and a heuristic estimate to efficiently search for a shortest path from the start position to the goal position.

The system also evaluates the search using path length, nodes explored, and path existence.