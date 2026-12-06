"""
Tic-Tac-Toe AI Search Visualizer
Algorithms: Breadth-First Search, Uniform-Cost Search, A*, Greedy Best-First,
and Depth-First Search.

Run:
    python tic_tac_toe_search.py

Uses only Python's standard library (Tkinter).
"""

import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
import heapq
import itertools

HUMAN = "X"
AI = "O"
EMPTY = " "


def winner(board):
    lines = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    )
    for a, b, c in lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def terminal(board):
    return winner(board) is not None or EMPTY not in board


def available_moves(board):
    return [i for i, value in enumerate(board) if value == EMPTY]


def heuristic(board, player=AI):
    """A simple positional estimate: open lines are good for O, bad for X."""
    opponent = HUMAN if player == AI else AI
    score = 0
    lines = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    )
    weights = {0: 0, 1: 1, 2: 8, 3: 100}
    for line in lines:
        values = [board[i] for i in line]
        if opponent not in values:
            score += weights[values.count(player)]
        if player not in values:
            score -= weights[values.count(opponent)]
    if board[4] == player:
        score += 3
    elif board[4] == opponent:
        score -= 3
    return score


def outcome_score(board):
    result = winner(board)
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    return 0


def minimax(board, turn, stats, memo):
    """Exact minimax value with memoization.
    Each unique (board, turn) state is evaluated only once."""
    key = (tuple(board), turn)
    if key in memo:
        return memo[key]

    stats["minimax_nodes"] += 1
    if terminal(board):
        value = outcome_score(board)
    else:
        values = []
        for move in available_moves(board):
            child = list(board)
            child[move] = turn
            next_turn = HUMAN if turn == AI else AI
            values.append(minimax(child, next_turn, stats, memo))
        value = max(values) if turn == AI else min(values)

    memo[key] = value
    return value


def ordered_moves(board, turn, algorithm, depth):
    """Order moves according to the selected search strategy."""
    moves = available_moves(board)
    ranked = []
    for move in moves:
        child = list(board)
        child[move] = turn
        h = heuristic(child, AI)
        # Prefer center/corners as a small tie-breaker.
        positional = 2 if move == 4 else (1 if move in (0, 2, 6, 8) else 0)
        ranked.append((move, h, positional))

    if algorithm in ("A* Search", "Greedy Search"):
        # A* includes path cost; greedy uses only the heuristic.
        if algorithm == "A* Search":
            ranked.sort(key=lambda item: (-(item[1] - depth), -item[2]))
        else:
            ranked.sort(key=lambda item: (-item[1], -item[2]))
    elif algorithm == "Depth First Search":
        ranked.sort(key=lambda item: (-item[2], item[0]))
    else:
        # BFS and UCS use a stable, breadth-first-like move order.
        ranked.sort(key=lambda item: item[0])
    return [item[0] for item in ranked]


def search_best_move(board, algorithm):
    """
    Search the complete small game tree, then choose the minimax-optimal move.
    The selected algorithm controls frontier traversal / successor ordering.
    Visited states are tracked so each unique board is expanded only once,
    and minimax results are cached, so the first move is computed instantly.
    """
    stats = {"visited": 0, "minimax_nodes": 0}
    root = tuple(board)

    if algorithm == "Breadth-First Search":
        frontier = deque([(root, AI, 0)])
        pop = frontier.popleft
        push = frontier.append
    elif algorithm == "Depth First Search":
        frontier = [(root, AI, 0)]
        pop = frontier.pop
        push = frontier.append
    elif algorithm == "Uniform-Cost Search":
        counter = itertools.count()
        frontier = [(0, next(counter), root, AI, 0)]
        def pop():
            cost, _, state, turn, depth = heapq.heappop(frontier)
            return state, turn, depth
        def push(item):
            state, turn, depth = item
            heapq.heappush(frontier, (depth, next(counter), state, turn, depth))
    elif algorithm == "A* Search":
        counter = itertools.count()
        frontier = [(0, next(counter), root, AI, 0)]
        def pop():
            _, _, state, turn, depth = heapq.heappop(frontier)
            return state, turn, depth
        def push(item):
            state, turn, depth = item
            # Lower f is expanded first. Heuristic is a rough distance-to-win estimate.
            h = -heuristic(state, AI)
            heapq.heappush(frontier, (depth + h, next(counter), state, turn, depth))
    else:  # Greedy Best-First Search
        counter = itertools.count()
        frontier = [(0, next(counter), root, AI, 0)]
        def pop():
            _, _, state, turn, depth = heapq.heappop(frontier)
            return state, turn, depth
        def push(item):
            state, turn, depth = item
            h = -heuristic(state, AI)
            heapq.heappush(frontier, (h, next(counter), state, turn, depth))

    seen = set()
    while frontier:
        state, turn, depth = pop()
        if state in seen:
            continue
        seen.add(state)
        stats["visited"] += 1
        if terminal(state):
            continue
        for move in ordered_moves(state, turn, algorithm, depth):
            child = list(state)
            child[move] = turn
            next_turn = HUMAN if turn == AI else AI
            child_state = tuple(child)
            if child_state not in seen:
                push((child_state, next_turn, depth + 1))

    # Minimax makes the final decision adversarially, rather than assuming
    # the human will cooperate with a path to an AI win.
    memo = {}
    best_value = float("-inf")
    best_moves = []
    for move in ordered_moves(board, AI, algorithm, 0):
        child = list(board)
        child[move] = AI
        value = minimax(child, HUMAN, stats, memo)
        if value > best_value:
            best_value = value
            best_moves = [move]
        elif value == best_value:
            best_moves.append(move)

    return best_moves[0], stats, best_value


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe | AI Search Algorithms")
        self.root.resizable(False, False)
        self.board = [EMPTY] * 9
        self.game_over = False
        self.human_turn = True

        self.algorithm = tk.StringVar(value="A* Search")
        self.status = tk.StringVar(value="Your turn — you are X.")
        self.stats_text = tk.StringVar(value="Search statistics will appear here.")

        self.build_ui()

    def build_ui(self):
        main = ttk.Frame(self.root, padding=16)
        main.grid(row=0, column=0)

        ttk.Label(main, text="TIC-TAC-TOE AI", font=("Arial", 19, "bold")).grid(
            row=0, column=0, columnspan=3, pady=(0, 4)
        )
        ttk.Label(main, text="You are X   •   Computer is O").grid(
            row=1, column=0, columnspan=3, pady=(0, 12)
        )

        ttk.Label(main, text="Choose the computer's search algorithm:").grid(
            row=2, column=0, columnspan=3, sticky="w"
        )
        choices = [
            "Breadth-First Search",
            "Uniform-Cost Search",
            "A* Search",
            "Greedy Search",
            "Depth First Search",
        ]
        picker = ttk.Combobox(
            main, textvariable=self.algorithm, values=choices,
            state="readonly", width=28
        )
        picker.grid(row=3, column=0, columnspan=3, sticky="ew", pady=(4, 12))

        self.buttons = []
        board_frame = ttk.Frame(main)
        board_frame.grid(row=4, column=0, columnspan=3, pady=4)
        for i in range(9):
            button = tk.Button(
                board_frame, text="", font=("Arial", 27, "bold"),
                width=4, height=1, relief="ridge", bg="white",
                activebackground="#e8eef7",
                command=lambda index=i: self.human_move(index)
            )
            button.grid(row=i // 3, column=i % 3, padx=3, pady=3, ipadx=3, ipady=5)
            self.buttons.append(button)

        ttk.Label(main, textvariable=self.status, font=("Arial", 11, "bold")).grid(
            row=5, column=0, columnspan=3, pady=(10, 5)
        )
        ttk.Label(main, textvariable=self.stats_text, justify="left",
                  wraplength=340).grid(row=6, column=0, columnspan=3, pady=5)

        controls = ttk.Frame(main)
        controls.grid(row=7, column=0, columnspan=3, pady=(10, 0))
        ttk.Button(controls, text="New game", command=self.new_game).grid(
            row=0, column=0, padx=5
        )
        ttk.Button(controls, text="How it works", command=self.show_help).grid(
            row=0, column=1, padx=5
        )

    def human_move(self, index):
        if self.game_over or not self.human_turn or self.board[index] != EMPTY:
            return
        self.board[index] = HUMAN
        self.refresh_board()
        if self.check_game_end():
            return
        self.human_turn = False
        self.status.set("Computer is searching...")
        self.root.after(180, self.computer_move)

    def computer_move(self):
        if self.game_over:
            return
        algorithm = self.algorithm.get()
        move, stats, value = search_best_move(self.board, algorithm)
        self.board[move] = AI
        self.refresh_board()
        self.stats_text.set(
            f"Algorithm: {algorithm}\n"
            f"Search states expanded: {stats['visited']}\n"
            f"Minimax nodes evaluated: {stats['minimax_nodes']}\n"
            f"Position value for O: {value}  (+1 win, 0 draw, -1 loss)"
        )
        if not self.check_game_end():
            self.human_turn = True
            self.status.set("Your turn — you are X.")

    def check_game_end(self):
        result = winner(self.board)
        if result == HUMAN:
            self.status.set("You win! Well played.")
            self.game_over = True
        elif result == AI:
            self.status.set("Computer wins.")
            self.game_over = True
        elif EMPTY not in self.board:
            self.status.set("It's a draw!")
            self.game_over = True
        return self.game_over

    def refresh_board(self):
        for i, value in enumerate(self.board):
            self.buttons[i].config(
                text="" if value == EMPTY else value,
                state="disabled" if value != EMPTY or self.game_over else "normal",
                disabledforeground="#183153" if value == HUMAN else "#a33b32"
            )

    def new_game(self):
        self.board = [EMPTY] * 9
        self.game_over = False
        self.human_turn = True
        self.status.set("Your turn — you are X.")
        self.stats_text.set("Search statistics will appear here.")
        self.refresh_board()

    def show_help(self):
        messagebox.showinfo(
            "Search algorithms",
            "BFS: explores states level by level.\n"
            "UCS: expands the lowest path-cost state; each move costs 1, "
            "so it behaves like BFS here.\n"
            "A*: uses path cost plus a heuristic estimate.\n"
            "Greedy: chooses the frontier state with the best heuristic.\n"
            "DFS: explores one branch deeply before backtracking.\n\n"
            "This is an adversarial game, so minimax is used to make the "
            "final move safely against an opponent. The selected search "
            "method changes the order in which states are explored. The "
            "complete small game tree is evaluated, so the computer plays "
            "optimally with every option."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()
