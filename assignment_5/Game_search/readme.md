# Game Search Algorithms in Artificial Intelligence

## Introduction

This project implements four Game Search Algorithms using Python. Tic-Tac-Toe is used as the example game to demonstrate how different search strategies select the best possible move.

## Algorithms Implemented

### 1. Minimax Search
- Used for two-player games.
- Considers both maximizing and minimizing players.
- Explores possible game states.
- Selects the move with the best possible outcome.

### 2. Alpha-Beta Pruning
- An optimization of the Minimax algorithm.
- Uses Alpha and Beta values.
- Prunes branches that cannot affect the final decision.
- Reduces unnecessary search operations.

### 3. Heuristic Alpha-Beta Search
- Uses heuristic evaluation to estimate the quality of a game state.
- Uses a predefined depth limit.
- Combines heuristic evaluation with Alpha-Beta pruning.
- Helps make decisions without exploring the entire game tree.

### 4. Monte Carlo Tree Search (MCTS)
- Uses random simulations to evaluate possible moves.
- Builds a search tree.
- Uses four main stages:
  1. Selection
  2. Expansion
  3. Simulation
  4. Backpropagation
- Selects the move with the highest number of visits.

## Technologies Used
- Python 3
- VS Code
- Random module
- Math module
- Unittest module

## Project Structure

```text
Assignment_1/
│
├── game_search.py
├── test_game_search.py
└── README.md
```

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python game_search.py
```

All four algorithms execute automatically.

## Testing

The project includes test cases to verify:

- Detection of a winning move.
- Minimax decision correctness.
- Alpha-Beta decision correctness.
- Heuristic Alpha-Beta decision correctness.
- Draw detection.
- Valid move selection by MCTS.

Execute the test cases using:

```bash
python -m unittest -v test_game_search.py
```

## Game Configuration

- Game: Tic-Tac-Toe
- Board Size: 3 × 3
- Maximizing Player: X
- Minimizing Player: O
- Heuristic Search Depth: 3
- MCTS Simulations: 500

## Conclusion

This project demonstrates four important game search algorithms in Artificial Intelligence. It explains how game trees, pruning, heuristic evaluation and random simulations can be used to make decisions in two-player games.
