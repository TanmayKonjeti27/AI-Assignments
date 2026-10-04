# Dynamic UGV A* Path-Finding Agent

## 1. Introduction

This project implements an A* (A-Star) search algorithm with dynamic replanning** for an **Unmanned Ground Vehicle (UGV)** operating in a grid-based environment.

Unlike the static-obstacle problem, where all obstacles are known before the UGV starts, this version considers a **dynamic environment** in which new obstacles can appear while the UGV is navigating.

The UGV continuously updates its environment and recalculates its path whenever the environment changes.

The UGV must:

- Start from a user-specified position.
- Reach a user-specified goal.
- Avoid static and newly appearing obstacles.
- Recalculate its route when the environment changes.
- Navigate toward the goal using the shortest available path.
- Report measures of effectiveness.



## 2. Problem Statement

In the original problem, all obstacles were assumed to be static and known **a-priori**.

In a real-world environment, obstacles may be dynamic and their future locations may not be known beforehand.

Therefore, the UGV must be able to:

1. Navigate through the environment.
2. Detect changes in the environment.
3. Update its internal grid representation.
4. Recalculate a path when the current path becomes unsuitable.
5. Continue navigating until it reaches the goal.

This project simulates such an environment by introducing new obstacles while the UGV is moving.



## 3. Algorithm Used

### A* Search with Dynamic Replanning

The project uses the A* search algorithm together with **dynamic replanning**.

A* uses the evaluation function:


f(n) = g(n) + h(n)


where:

- g(n) = actual cost from the current path's start position to node n.
- h(n) = estimated cost from node n to the goal.
- f(n) = estimated total cost through node n.

When the environment changes, A* is run again from the UGV's current position.



## 4. Heuristic Function

The UGV moves in four directions:

- Up
- Down
- Left
- Right

Therefore, the project uses **Manhattan distance** as the heuristic.


h(n) = |x_1-x_2| + |y_1-y_2|


where:

- (x1, y1) = current position.
- (x2, y2) = goal position.



## 5. State Representation

Each cell in the grid represents a state.

Example:


(0,0)  (0,1)  (0,2)
(1,0)  (1,1)  (1,2)
(2,0)  (2,1)  (2,2)


The UGV can move between neighboring cells using four possible actions:


        Up
         ↑
         |
Left ← (x,y) → Right
         |
         ↓
       Down


Cells outside the grid and cells containing obstacles cannot be used.



## 6. Environment Representation

The environment is stored as a grid.

| Symbol | Meaning |
|||
| S | Initial start position |
| U | Current UGV position |
| G | Goal position |
| X | Obstacle |
| . | Free cell |
| * | Current planned path |

Example:


S * * . X . .
. . * . X . .
. X * * * . .
. . . X * * .
. . . . . * G


The grid acts as the UGV's internal representation of the environment.



## 7. Initial Obstacle Density

The user can select one of three initial obstacle densities:

| Choice | Density | Description |
||:||
| Low | 10% | Fewer obstacles |
| Medium | 30% | Moderate obstacles |
| High | 50% | More obstacles |

The initial obstacles are randomly generated.

The start and goal cells are kept free.



## 8. Dynamic Obstacles

The major difference from the previous static-obstacle problem is that the environment can change while the UGV is moving.

A new obstacle is randomly introduced into the grid.

Conceptually:


Before movement:

S * * * * . .
. . . . . . .
. . X . . . G


After a dynamic obstacle appears:


S * * X * . .
. . . . . . .
. . X . . . G


The previous path may now be blocked.

The UGV therefore needs to calculate a new path.



## 9. Dynamic Replanning

The UGV does not calculate one path and blindly follow it.

Instead, it repeatedly performs:


Sense Environment
       ↓
Update Grid
       ↓
Run A*
       ↓
Find Current Best Path
       ↓
Move One Step
       ↓
Environment Changes
       ↓
Run A* Again
       ↓
Continue


The A* algorithm is therefore used repeatedly from the UGV's current position.



## 10. Working of the Agent

The complete process is:

1. The user enters the start position.
2. The user enters the goal position.
3. The user selects obstacle density.
4. The initial grid is generated.
5. A* finds a path from the current UGV position to the goal.
6. The UGV moves one step along the path.
7. A dynamic obstacle is introduced into the environment.
8. The grid is updated.
9. A* is executed again from the UGV's new position.
10. A new path is calculated.
11. The UGV continues moving.
12. Steps 7–11 are repeated until the goal is reached or no valid path exists.



## 11. Dynamic Replanning Code Concept

The key part of the implementation is:

python
add_dynamic_obstacle(
    grid,
    current,
    goal
)


This simulates a change in the environment.

A* is then called again:

python
path = a_star(
    grid,
    current,
    goal
)


The important difference is that current is no longer the original start position.

It is the UGV's **current position**.

Therefore:


Original:

Start → Goal

Dynamic environment:

Current UGV Position → Goal




## 12. Measures of Effectiveness

The dynamic UGV is evaluated using the following measures.

### Path Length

The total number of movements made by the UGV.


text{Path Length} = {Total Number of Moves}


Example:


Total Path Length: 35




### Number of Replans

The number of times A* has to calculate a new path because the environment changes.

Example:


Number of Replans: 12


A larger number of replans indicates that the environment changed frequently during navigation.



### Goal Reached

Indicates whether the UGV successfully reached the goal.


GOAL REACHED


or:


UGV COULD NOT REACH THE GOAL




## 13. Difference Between Static and Dynamic Environments

| Static Environment | Dynamic Environment |
|||
| Obstacles are known beforehand | New obstacles may appear |
| Obstacles do not change | Environment can change |
| A* can run once | A* is repeatedly replanned |
| Path can remain valid | Existing path may become invalid |
| Fixed map | Continuously updated map |
| No replanning required | Replanning is required |

### Static approach


Known Map
   ↓
A*
   ↓
Path
   ↓
Goal


### Dynamic approach


Initial Map
   ↓
A*
   ↓
Move
   ↓
Environment Changes
   ↓
Update Map
   ↓
A*
   ↓
New Path
   ↓
Move
   ↓
Repeat




## 14. Technologies Used

- **Python**
- heapq — Priority Queue
- random — Random obstacle generation

No external dataset is required.

The environment is simulated programmatically.



## 15. Project Flow


Start
  ↓
User enters Start
  ↓
User enters Goal
  ↓
User selects Density
  ↓
Generate Initial Grid
  ↓
Run A*
  ↓
Find Path
  ↓
Move UGV One Step
  ↓
Dynamic Obstacle Appears
  ↓
Update Grid
  ↓
Run A* Again
  ↓
Find New Path
  ↓
Move Again
  ↓
Goal Reached?
  ↓
 ┌───────────────┐
 │               │
 No              Yes
 │               │
 ↓               ↓
Replan          Stop
 │
 └──→ Continue




## 16. Conclusion

This project extends the static-obstacle UGV path-finding problem to a **dynamic environment**.

In the static version, the complete obstacle map is known before navigation begins. In the dynamic version, the environment can change while the UGV is moving.

The UGV therefore updates its grid and uses A* dynamic replanning** to calculate a new path from its current position to the goal.

The approach demonstrates how a path-finding agent can adapt to changes in its environment instead of relying on a single precomputed path.