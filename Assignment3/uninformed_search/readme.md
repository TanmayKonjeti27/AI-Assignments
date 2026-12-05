# Uninformed Search Algorithms in Artificial Intelligence

## Introduction
This project implements six Uninformed Search Algorithms using Python. These algorithms explore the search space without using heuristic information to find the goal state.

All six algorithms execute automatically one after another when the Python program is run.

## Algorithms Implemented

1. **Breadth First Search (BFS)**
   - Explores nodes level by level.
   - Uses a Queue (FIFO).

2. **Depth First Search (DFS)**
   - Explores one branch completely before backtracking.
   - Uses a Stack (LIFO).

3. **Uniform Cost Search (UCS)**
   - Expands the node with the lowest path cost.
   - Uses a Priority Queue.

4. **Depth Limited Search (DLS)**
   - Performs DFS with a predefined depth limit.
   - Prevents searching beyond the specified depth.

5. **Iterative Deepening Depth First Search (IDDFS)**
   - Repeatedly performs Depth Limited Search.
   - Increases the depth limit in each iteration.

6. **Bidirectional Search**
   - Searches simultaneously from the start node and goal node.
   - Stops when both searches meet.

## Technologies Used
- Python 3
- VS Code
- Collections module (`deque`)

## Project Structure

```text
Uninformed_Search/
│
├── uninformed_search.py
└── README.md
```

## How to Run

1. Install Python 3 on your system.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute the following command:

```bash
python uninformed_search.py
```

## Input Details

The program uses a predefined graph.

- Start Node: A
- Goal Node: G
- Depth Limit: 2
- Maximum Depth for IDDFS: 3

## Execution

When the program runs, all six search algorithms execute automatically in the following order:

1. Breadth First Search
2. Depth First Search
3. Uniform Cost Search
4. Depth Limited Search
5. Iterative Deepening DFS
6. Bidirectional Search

The program displays the node traversal order and goal-search results. Uniform Cost Search also displays the final path and total cost.

## Conclusion

This project demonstrates the working of six important Uninformed Search Algorithms in Artificial Intelligence. It helps understand how different search strategies explore a graph and reach a goal state using different data structures and techniques.