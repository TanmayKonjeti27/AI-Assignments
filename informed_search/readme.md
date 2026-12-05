# Informed Search Algorithms in Artificial Intelligence

## Introduction
This project implements two important Informed Search Algorithms using Python. Informed search algorithms use heuristic information to guide the search towards the goal state.

Both algorithms execute automatically one after another when the Python program is run.

## Algorithms Implemented

### 1. Greedy Best-First Search
- Selects the next node based on the lowest heuristic value.
- Uses heuristic function h(n).
- Expands the node that appears closest to the goal.
- Uses a Priority Queue.

### 2. A* Search
- Uses both actual path cost and estimated heuristic cost.
- Finds an optimal path when the heuristic is admissible and the required search conditions are satisfied.
- Uses a Priority Queue.
- Evaluation function:

  f(n) = g(n) + h(n)

  Where:
  - g(n): Actual cost from the start node to the current node.
  - h(n): Estimated cost from the current node to the goal.
  - f(n): Total estimated cost.

## Technologies Used
- Python 3
- VS Code

## Project Structure

```text
Informed_Search/
│
├── informed_search.py
└── README.md
```

## How to Run

1. Install Python 3 on your system.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute the following command:

```bash
python informed_search.py
```

## Input Details

The program uses a predefined graph with heuristic values.

- Start Node: A
- Goal Node: G
- Heuristic values: Predefined for each node.
- Edge costs: Predefined in the graph.

## Execution

When the program runs, both algorithms execute automatically in the following order:

1. Greedy Best-First Search
2. A* Search

The program displays the visited nodes, goal-search result, and path cost where applicable.

## Difference Between Greedy Best-First Search and A*

| Greedy Best-First Search | A* Search |
|---|---|
| Uses h(n) | Uses g(n) + h(n) |
| Considers heuristic cost | Considers actual and heuristic cost |
| May not find the optimal path | Finds an optimal path under suitable conditions |
| Usually explores towards the estimated goal | Balances actual cost and estimated goal cost |

## Conclusion

This project demonstrates two important Informed Search Algorithms in Artificial Intelligence. It explains how heuristic information helps guide the search process and how Greedy Best-First Search and A* Search differ in finding a path to the goal state.