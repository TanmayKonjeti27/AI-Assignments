
import random
import math


# Tic Tac Toe Board
def display(board):
    for i in range(0, 9, 3):
        print(board[i], "|", board[i + 1], "|", board[i + 2])
        if i < 6:
            print("----------")


def check_winner(board):
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in lines:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None


def get_moves(board):
    return [i for i in range(9) if board[i] == " "]


# 1. MINIMAX SEARCH
def minimax(board, player):
    result = check_winner(board)

    if result == "X":
        return 1, None

    if result == "O":
        return -1, None

    if result == "Draw":
        return 0, None

    best_move = None

    if player == "X":
        best_score = -math.inf

        for move in get_moves(board):
            board[move] = player
            score, _ = minimax(board, "O")
            board[move] = " "

            if score > best_score:
                best_score = score
                best_move = move

        return best_score, best_move

    else:
        best_score = math.inf

        for move in get_moves(board):
            board[move] = player
            score, _ = minimax(board, "X")
            board[move] = " "

            if score < best_score:
                best_score = score
                best_move = move

        return best_score, best_move


# 2. ALPHA-BETA PRUNING
def alpha_beta(board, player, alpha, beta):
    result = check_winner(board)

    if result == "X":
        return 1, None

    if result == "O":
        return -1, None

    if result == "Draw":
        return 0, None

    best_move = None

    if player == "X":
        best_score = -math.inf

        for move in get_moves(board):
            board[move] = player
            score, _ = alpha_beta(board, "O", alpha, beta)
            board[move] = " "

            if score > best_score:
                best_score = score
                best_move = move

            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score, best_move

    else:
        best_score = math.inf

        for move in get_moves(board):
            board[move] = player
            score, _ = alpha_beta(board, "X", alpha, beta)
            board[move] = " "

            if score < best_score:
                best_score = score
                best_move = move

            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score, best_move


# 3. HEURISTIC EVALUATION
def heuristic(board):
    result = check_winner(board)

    if result == "X":
        return 100

    if result == "O":
        return -100

    if result == "Draw":
        return 0

    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    score = 0

    for a, b, c in lines:
        line = [board[a], board[b], board[c]]

        if "O" not in line:
            score += line.count("X") ** 2

        if "X" not in line:
            score -= line.count("O") ** 2

    if board[4] == "X":
        score += 3

    elif board[4] == "O":
        score -= 3

    return score


# 4. HEURISTIC ALPHA-BETA SEARCH
def heuristic_alpha_beta(board, player, depth, alpha, beta):
    result = check_winner(board)

    if result is not None:
        return heuristic(board), None

    if depth == 0:
        return heuristic(board), None

    best_move = None

    if player == "X":
        best_score = -math.inf

        for move in get_moves(board):
            board[move] = player

            score, _ = heuristic_alpha_beta(
                board, "O", depth - 1, alpha, beta
            )

            board[move] = " "

            if score > best_score:
                best_score = score
                best_move = move

            alpha = max(alpha, best_score)

            if alpha >= beta:
                break

        return best_score, best_move

    else:
        best_score = math.inf

        for move in get_moves(board):
            board[move] = player

            score, _ = heuristic_alpha_beta(
                board, "X", depth - 1, alpha, beta
            )

            board[move] = " "

            if score < best_score:
                best_score = score
                best_move = move

            beta = min(beta, best_score)

            if alpha >= beta:
                break

        return best_score, best_move


# 5. MONTE CARLO TREE SEARCH
class Node:
    def __init__(self, board, player, parent=None, move=None):
        self.board = board[:]
        self.player = player
        self.parent = parent
        self.move = move
        self.children = []
        self.untried_moves = get_moves(board)
        self.visits = 0
        self.wins = 0


def rollout(board, player, root_player):
    while check_winner(board) is None:
        moves = get_moves(board)
        move = random.choice(moves)
        board[move] = player

        if player == "X":
            player = "O"
        else:
            player = "X"

    result = check_winner(board)

    if result == "Draw":
        return 0.5

    if result == root_player:
        return 1

    return 0


def mcts(board, player, iterations=500):
    root_player = player
    root = Node(board, player)

    for _ in range(iterations):
        node = root

        # Selection
        while not node.untried_moves and node.children:
            if node.player == root_player:
                node = max(
                    node.children,
                    key=lambda child: (
                        child.wins / child.visits
                        + math.sqrt(2 * math.log(node.visits) /
                                    child.visits)
                    )
                )
            else:
                node = max(
                    node.children,
                    key=lambda child: (
                        1 - child.wins / child.visits
                        + math.sqrt(2 * math.log(node.visits) /
                                    child.visits)
                    )
                )

        # Expansion
        if node.untried_moves:
            move = random.choice(node.untried_moves)
            node.untried_moves.remove(move)

            new_board = node.board[:]
            new_board[move] = node.player

            if node.player == "X":
                next_player = "O"
            else:
                next_player = "X"

            child = Node(new_board, next_player, node, move)
            node.children.append(child)
            node = child

        # Simulation
        result = rollout(node.board[:], node.player, root_player)

        # Backpropagation
        while node is not None:
            node.visits += 1
            node.wins += result
            node = node.parent

    best_child = max(root.children, key=lambda child: child.visits)

    return best_child.move


# EXECUTE ALL FOUR ALGORITHMS
board = [" "] * 9

print("\nINITIAL BOARD")
display(board)

print("\n1. MINIMAX SEARCH")
score, move = minimax(board, "X")
print("Best Move:", move)
print("Score:", score)

print("\n2. ALPHA-BETA SEARCH")
score, move = alpha_beta(
    board, "X", -math.inf, math.inf
)
print("Best Move:", move)
print("Score:", score)

print("\n3. HEURISTIC ALPHA-BETA SEARCH")
score, move = heuristic_alpha_beta(
    board, "X", 3, -math.inf, math.inf
)
print("Best Move:", move)
print("Heuristic Score:", score)

print("\n4. MONTE CARLO TREE SEARCH")
random.seed(42)
move = mcts(board, "X", 500)
print("Best Move:", move)

board[move] = "X"

print("\nBOARD AFTER MCTS MOVE")
display(board)
