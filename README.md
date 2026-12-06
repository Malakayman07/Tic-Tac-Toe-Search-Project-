# 🎮 Tic-Tac-Toe AI Search Project

An interactive **Tic-Tac-Toe game powered by Artificial Intelligence**, built with Python and Tkinter. The project demonstrates five different AI search algorithms and uses the Minimax algorithm to make optimal decisions against a human player.

## 📌 Project Overview

This project allows a human player (**X**) to compete against a computer player (**O**) through a graphical user interface.

Users can select between five search algorithms from a dropdown menu and observe how each algorithm explores the game states. The computer uses **Minimax with Memoization** to determine its final move, ensuring optimal gameplay.

The main goal is to demonstrate how different AI search strategies work and how adversarial search can be applied to decision-making problems.

## ✨ Features

- Interactive graphical interface built with Tkinter.
- Human vs. AI gameplay.
- Five implemented AI search algorithms.
- Heuristic evaluation of board positions.
- Minimax algorithm for optimal decision-making.
- Memoization to avoid repeated state evaluations.
- Tracking the number of explored states.
- Automatic detection of wins, losses, and draws.
- Option to restart the game and select another algorithm.

## 🧠 Implemented Search Algorithms

The project implements five fundamental AI search algorithms:

| Algorithm | Description | Data Structure |
|---|---|---|
| BFS | Explores states level by level. | Queue |
| DFS | Explores one branch before backtracking. | Stack |
| UCS | Expands the state with the lowest path cost. | Priority Queue |
| A* | Uses path cost and heuristic evaluation. | Priority Queue |
| Greedy Best-First Search | Selects states based on heuristic values. | Priority Queue |

### Minimax Algorithm

Minimax is used to determine the computer's final move because Tic-Tac-Toe is an adversarial game involving two competing players.

- **AI (O):** Maximizes the game score.
- **Human (X):** Minimizes the game score.
- **Memoization:** Stores previously evaluated states to avoid unnecessary calculations.

The computer plays optimally, meaning it cannot be defeated when making its decisions correctly.

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **Tkinter** – Graphical User Interface.
- **Collections (deque)** – BFS implementation.
- **Heapq** – Priority queues for UCS, A*, and Greedy Search.
- **Itertools** – Priority queue tie-breaking.
- **Minimax** – Adversarial decision-making.
- **Heuristic Evaluation** – Board position assessment.

## ⚙️ How It Works

1. The human player starts by selecting an empty cell and placing X.
2. The user selects a search algorithm from the dropdown menu.
3. The AI explores possible game states using the selected algorithm.
4. The program evaluates the possible moves using Minimax.
5. The computer selects its optimal move and places O.
6. The interface displays search statistics and updates the game status.
7. The process continues until a player wins or the game ends in a draw.

## 🚀 Getting Started

### Prerequisites

Make sure Python 3 is installed on your computer.

### Installation

1. Clone the repository:

   ```bash
   git clone <YOUR_REPOSITORY_URL>
   ```

2. Navigate to the project directory:

   ```bash
   cd Tic-Tac-Toe-Search-Project
   ```

3. Run the application:

   ```bash
   python main.py
   ```

   Replace `main.py` with the actual name of your Python entry-point file if different.

## 📚 Key AI Concepts Demonstrated

- State-space representation.
- Frontier and explored sets.
- Tree and graph search.
- Path cost and heuristic functions.
- Priority queues.
- Adversarial search.
- Minimax decision-making.
- Memoization and computational efficiency.

## 🔮 Future Improvements

- Implement Alpha-Beta Pruning to optimize Minimax.
- Add more board sizes and game variations.
- Improve the visualization of explored game states.
- Compare algorithm performance through additional statistics.
- Allow the selected search algorithm to influence the final decision directly.

## 👩‍💻 Project Purpose

This project was developed as a practical application of **Artificial Intelligence search algorithms**, demonstrating how different search strategies can explore a problem space and how Minimax enables intelligent decision-making in competitive environments.

---

**Built with Python ❤️ and Artificial Intelligence.**
