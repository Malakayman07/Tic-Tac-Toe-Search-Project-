Tic-Tac-Toe Search Project: Technical Documentation
Code walkthrough, algorithm descriptions, and anticipated discussion questions
1. Project Overview
•	The application is a Tic-Tac-Toe game in which the human player uses X and the computer player uses O. The graphical interface is implemented with Tkinter.
•	The user selects a search algorithm from a drop-down list. The computer then selects its move in two stages:
a.	Search: the program traverses the game tree using the selected algorithm and records the number of states expanded.
b.	Minimax: the final move is determined by Minimax, because the game involves an opposing player.
•	Result: the computer plays optimally. It cannot be defeated, and the best outcome available to the human player is a draw.
2. Code Structure
Component	Responsibility
winner, terminal, available_moves	Game rules
heuristic	Estimates the value of a board position (used by A* and Greedy Best-First Search)
outcome_score	Terminal value: +1, 0, or -1
minimax	Final decision (with memoization)
ordered_moves	Orders the moves according to the selected algorithm
search_best_move	Core routine: performs the search and selects the move
TicTacToeApp	Graphical user interface (Tkinter)
3. Search Problem Formulation
Element	Implementation
State	A tuple of nine elements (X, O, or empty)
Initial state	The current board, with O to move
Actions	available_moves: the empty cells
Transition	A copy of the board (child) with the player's symbol placed in the selected cell
Goal / terminal test	terminal(): a win or a draw
Path cost g(n)	depth (each move has a cost of 1)
Frontier	deque, list, or heap, depending on the algorithm
Explored set	seen
BFS, DFS, UCS, A*, and Greedy Best-First Search differ in a single respect: which state is removed from the frontier first.
4. Helper Functions
4.1 winner(board)
lines = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))
for a, b, c in lines:
    if board[a] != EMPTY and board[a] == board[b] == board[c]:
        return board[a]
return None
•	lines contains the eight winning lines (three rows, three columns, and two diagonals).
•	The for loop iterates over each line.
•	Condition: the first cell is not empty and all three cells contain the same symbol.
•	The function returns X or O if a winner exists, and None otherwise.
4.2 terminal and available_moves
•	terminal: the game is over if there is a winner or if no empty cells remain (a draw).
•	available_moves: a list comprehension that returns the indices of the empty cells. These indices are the available actions.
4.3 heuristic(board, player=AI)
The heuristic is an evaluation function: the higher the value, the more favorable the board is for O.
weights = {0: 0, 1: 1, 2: 8, 3: 100}
for line in lines:
    values = [board[i] for i in line]
    if opponent not in values:
        score += weights[values.count(player)]
    if player not in values:
        score -= weights[values.count(opponent)]
if board[4] == player: score += 3
elif board[4] == opponent: score -= 3
•	For each line that contains no opponent symbol, the line remains open to the player, and points are added according to the number of the player's symbols in it (1 symbol adds 1, 2 symbols add 8, 3 symbols add 100).
•	The same logic applies in reverse: if a line is open to the opponent, points are deducted.
•	The center cell (index 4) contributes ±3, because it is the strongest position on the board.
•	The weights grow rapidly (1, 8, 100) so that a line close to completion carries far more weight than a line containing a single symbol.
4.4 outcome_score
The function returns +1 if O has won, -1 if X has won, and 0 otherwise (a draw). This is the value used by Minimax.
5. Minimax
General description: Minimax is an algorithm for two-player games. Player O seeks to maximize the value, player X seeks to minimize it, and the opponent is assumed to play optimally.
def minimax(board, turn, stats, memo):
    key = (tuple(board), turn)
    if key in memo:
        return memo[key]
    stats['minimax_nodes'] += 1
    if terminal(board):
        value = outcome_score(board)
    else:
        values = []
        for move in available_moves(board):
            child = list(board); child[move] = turn
            next_turn = HUMAN if turn == AI else AI
            values.append(minimax(child, next_turn, stats, memo))
        value = max(values) if turn == AI else min(values)
    memo[key] = value
    return value
•	key: the pair (board, turn), which uniquely identifies a state.
•	If key exists in memo, the stored result is returned immediately (memoization), so each state is evaluated only once.
•	stats counts the nodes that were actually evaluated.
•	If the state is terminal, the function returns +1, 0, or -1.
•	Otherwise, it tries every available move and recursively evaluates the resulting state for the other player.
•	When it is O's turn, the function takes the max; when it is X's turn, it takes the min.
•	Memoization substantially reduces the computation: the complete game tree contains approximately 550,000 nodes, whereas the number of unique states is only about 5,478.
6. Search Algorithms
6.1 Breadth-First Search (BFS)
General description: BFS expands states level by level, beginning with those nearest to the initial state. It uses a queue (FIFO). It is complete, and it is optimal when all step costs are equal. Its main limitation is memory consumption, O(b^d).
In the code:
frontier = deque([(root, AI, 0)])
pop = frontier.popleft
push = frontier.append
•	deque provides a fast popleft operation (FIFO).
•	Each element is a tuple of (state, turn, depth).
•	pop and push are defined as variables so that the same loop can serve every algorithm.
•	Move order: by cell index, from 0 to 8 (the else branch of ordered_moves).
6.2 Depth-First Search (DFS)
General description: DFS explores one branch to its end and then backtracks. It uses a stack (LIFO). Its memory requirement is low, O(b·m), but it is not optimal. In graphs that contain cycles, it may fail to terminate if no explored set is used.
In the code:
frontier = [(root, AI, 0)]
pop = frontier.pop      # the most recently added element is removed first
push = frontier.append
•	list.pop() removes the last element, which gives LIFO behavior.
•	In ordered_moves, moves are sorted (center, then corners, then the remaining cells) using key=(-positional, index).
•	Note: because the stack removes the last element added, the most recently added move is the first to be expanded.
6.3 Uniform-Cost Search (UCS)
General description: UCS expands the state with the lowest path cost g(n), using a priority queue. It is always optimal when step costs are positive. When every move costs 1, its behavior is identical to that of BFS.
In the code:
counter = itertools.count()
frontier = [(0, next(counter), root, AI, 0)]
def pop():
    cost, _, state, turn, depth = heapq.heappop(frontier)
    return state, turn, depth
def push(item):
    state, turn, depth = item
    heapq.heappush(frontier, (depth, next(counter), state, turn, depth))
•	The priority is depth (the path cost; each move costs 1).
•	heapq removes the smallest element.
•	counter is a sequence number that serves as a tie-breaker. When priorities are equal, the earliest inserted element is removed first (FIFO), and Python is prevented from comparing the remaining tuple elements.
•	cost in pop is not used; it is only unpacked from the tuple.
•	For this reason, the help text in the program states that UCS behaves like BFS.
6.4 A* Search
General description: A* selects the state with the lowest f(n) = g(n) + h(n), where g is the cost incurred so far and h is the estimated remaining cost to the goal. It is optimal and complete provided that h is admissible (it never overestimates the cost), and, for graph search, consistent.
In the code:
def push(item):
    state, turn, depth = item
    h = -heuristic(state, AI)
    heapq.heappush(frontier, (depth + h, next(counter), state, turn, depth))
•	g = depth.
•	heuristic returns a larger value for a position that is more favorable to O, whereas the heap removes the smallest value. The value is therefore multiplied by -1, so that the best state has the lowest f.
•	The priority is depth + h.
•	In ordered_moves, moves are sorted by -(h - depth). Because the depth is identical for all children, there is no practical difference from Greedy Best-First Search.
•	Discussion point: the heuristic used here is an estimate of position quality rather than an actual distance to the goal, and it can be negative. It is therefore not admissible in the theoretical sense.
6.5 Greedy Best-First Search
General description: Greedy Best-First Search relies on h(n) alone and ignores the cost already incurred. It is generally fast, but it is neither optimal nor always complete.
In the code:
def push(item):
    state, turn, depth = item
    h = -heuristic(state, AI)
    heapq.heappush(frontier, (h, next(counter), state, turn, depth))
•	Difference from A*: the priority is h alone, without depth.
•	In ordered_moves, moves are sorted by -h, and then by position (center or corner).
7. ordered_moves(board, turn, algorithm, depth)
The function returns the available moves in an order that varies according to the algorithm.
1.	For each move, it creates child and computes h = heuristic(child, AI).
2.	positional: 2 for the center, 1 for the corners, and 0 for all other cells (used as a tie-breaker).
3.	Ordering:
o	A*: -(h - depth), then position.
o	Greedy: -h, then position.
o	DFS: position, then cell index.
o	BFS / UCS: cell index, from 0 to 8.
4.	The function returns the move indices only.
8. search_best_move(board, algorithm): Step by Step
1.	Initialize stats and root = tuple(board).
2.	Select frontier, pop, and push according to the algorithm (see the preceding sections).
3.	Search loop:
seen = set()
while frontier:
    state, turn, depth = pop()
    if state in seen: continue
    seen.add(state)
    stats['visited'] += 1
    if terminal(state): continue
    for move in ordered_moves(state, turn, algorithm, depth):
        ...
        if child_state not in seen:
            push((child_state, next_turn, depth + 1))
o	pop() removes a state according to the algorithm.
o	If the state has already been visited (seen), it is skipped, because the same board can be reached through more than one sequence of moves.
o	visited is incremented.
o	If the state is terminal, it is not expanded further.
o	Otherwise, the child states are generated and added with push, with the depth increased by 1.
4.	Final decision: for each move available to O, minimax(child, HUMAN, ...) is computed, and the moves with the highest value are retained in best_moves.
5.	The function returns best_moves[0] (the first move with the best value), together with the statistics and best_value.
9. User Interface: TicTacToeApp
Method	Responsibility
__init__	Initializes the board and the interface variables (StringVar)
build_ui	Draws the title, the combobox, the board buttons, and the status label
human_move	Records the move of X, checks for the end of the game, and then invokes the computer's move after 180 ms (root.after)
computer_move	Calls search_best_move, places O, and displays the statistics
check_game_end	Determines whether X has won, O has won, or the game is a draw
refresh_board	Updates the cell text and colors, and disables occupied cells
new_game	Resets the game state
show_help	Displays a message describing the algorithms
10. Important Clarification for the Discussion
The implementation behavior should be described accurately: the program performs a complete search over all states (using seen), and the final move is determined by Minimax rather than by the selected algorithm.
•	The selected algorithm actually changes two things: (1) the order in which states are expanded from the frontier, and (2) the order of the moves in ordered_moves, which affects move selection when several moves have the same value (the first is taken).
•	The Search states expanded count will generally be the same value for every algorithm, because each algorithm eventually expands all states. This should be verified experimentally before the discussion.
•	This is intentional in the design. Because the game involves an opponent, search alone (as in BFS) assumes that the opponent will cooperate. Minimax is therefore used so that the final decision is safe.
11. Anticipated Questions and Responses
1. Why was Minimax used when A* and BFS are available? Because Tic-Tac-Toe is an adversarial game. Conventional search algorithms look for a path to a goal and implicitly assume cooperation, whereas here the opponent actively tries to prevent the goal. Minimax guarantees the best achievable outcome against an optimal opponent.
2. What distinguishes the algorithms in the code? The method used to select a state from the frontier (a queue, a stack, or a heap with different priorities) and the order of the moves in ordered_moves.
3. Why does UCS behave like BFS? Because every move has a cost of 1, so the state with the lowest cost is the state at the shallowest depth.
4. What is the difference between A* and Greedy Best-First Search? A* uses g + h (which includes the path cost), whereas Greedy Best-First Search uses h alone.
5. Why is a negative sign applied in -heuristic? Because the heuristic returns a higher value for a better position, whereas heapq removes the smallest value first.
6. Why is a counter used in the heap? So that, when priorities are equal, the earliest inserted element is removed first (FIFO) and the state tuples themselves are never compared.
7. Why are both seen and memo used? seen prevents the same board from being expanded more than once, and memo prevents Minimax from recomputing the same state. Together, they keep the response time immediate.
8. Can the computer lose? No. It plays optimally, and its worst possible outcome is a draw.
9. What improvements are possible? Alpha-beta pruning; a depth limit combined with a heuristic for larger games (such as Connect-4); or allowing the search itself to influence the final decision.
12. Quick Comparison
Algorithm	Data structure	Priority	Optimal?	In the code
BFS	Queue (deque)	Shallowest depth	Yes (equal step costs)	popleft
DFS	Stack (list)	Deepest	No	pop
UCS	Heap	g = depth	Yes	Equivalent to BFS here
A*	Heap	g + h	If h is admissible	depth + h
Greedy	Heap	h only	No	h

