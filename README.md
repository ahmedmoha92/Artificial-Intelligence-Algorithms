# Artificial Intelligence Algorithms - Mini Project

A comprehensive collection of classic AI algorithms and machine learning implementations, including graph search algorithms, game theory approaches, and neural network models.

## 🎯 Project Overview

This project implements various fundamental algorithms used in Artificial Intelligence, covering:
- **Graph Search Algorithms**: BFS, DFS, A*, Greedy Search
- **Game Theory**: Minimax, Alpha-Beta Pruning
- **Machine Learning**: Perceptron, Backpropagation
- **Utility Functions**: Cost calculation and decision-making

## 📁 Project Structure

```
├── BFS.py                      # Breadth-First Search with cost tracking
├── DFS.py                      # Depth-First Search implementation
├── AStar.py                    # A* pathfinding algorithm
├── Greedy.py                   # Greedy search algorithm
├── MinMax.py                   # Minimax game theory algorithm
├── AlphBeta.py                 # Alpha-Beta pruning optimization
├── Perceptron.py               # Neural network perceptron (Python)
├── Perceptron.java             # Neural network perceptron (Java)
├── Rétropropagation.py         # Backpropagation neural network training
├── Decision.py                 # Decision-making algorithms
├── cost.py                     # Cost calculation utilities
└── README.md                   # This file
```

## 🔍 Algorithm Descriptions

### Graph Search Algorithms

#### **BFS (Breadth-First Search)**
- Explores all nodes at the current depth level before moving deeper
- Finds the shortest path in unweighted graphs
- Tracks path and total cost

#### **DFS (Depth-First Search)**
- Explores as far as possible along each branch before backtracking
- Memory efficient for deep trees
- Useful for topological sorting

#### **A* (A-Star)**
- Informed search algorithm combining cost with heuristic estimation
- Optimal pathfinding with heuristic guidance
- Widely used in game development and robotics

#### **Greedy Search**
- Selects the locally optimal choice at each step
- Faster but doesn't guarantee optimal solutions
- Useful for optimization problems

### Game Theory Algorithms

#### **Minimax**
- Minimizes the maximum loss in adversarial games
- Perfect for turn-based games (Chess, Tic-Tac-Toe)
- Assumes both players play optimally

#### **Alpha-Beta Pruning**
- Optimization of Minimax algorithm
- Eliminates branches that won't affect the final decision
- Significantly reduces computation time

### Machine Learning

#### **Perceptron**
- Binary classifier using a simple neural network
- Implements training with weight updates
- Available in both Python and Java

#### **Backpropagation (Rétropropagation)**
- Trains multi-layer neural networks
- Calculates gradients using chain rule
- Enables learning from examples

#### **Decision**
- Decision tree or decision-making algorithms
- Evaluates options based on criteria

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Java 8+ (for Java implementations)
- NumPy (for numerical computations)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/AI-Algorithms.git
cd AI-Algorithms

# Install Python dependencies
pip install numpy
```

### Running Examples

```python
# Run BFS algorithm
python BFS.py

# Run Minimax algorithm
python MinMax.py

# Run Perceptron training
python Perceptron.py

# Run Backpropagation
python Rétropropagation.py
```

```bash
# Compile and run Java Perceptron
javac Perceptron.java
java Perceptron
```

## 📊 Usage Examples

### BFS Search
```python
from BFS import bfs_with_cost

graph = {
    'S': [('B', 2), ('C', 1)],
    'B': [('E', 7)],
    'C': [('G', 15)],
    'G': []
}

bfs_with_cost(graph, 'S', 'G')
```

### Minimax Algorithm
```python
from MinMax import minimax

scores = [3, 5, 2, 9, 12, 5, 23, 23]
optimal_value = minimax(0, 0, True, scores, tree_depth)
print(f"Optimal Value: {optimal_value}")
```

### Perceptron Training
```python
from Perceptron import Perceptron
import numpy as np

perceptron = Perceptron()
inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
targets = np.array([0, 1, 1, 1])
perceptron.train(inputs, targets)
```

## 🎓 Learning Objectives

This project covers:
- Fundamental graph traversal techniques
- Heuristic search strategies
- Game-theoretic approaches to decision-making
- Basic neural network architectures
- Weight optimization and learning algorithms

## 📚 Key Concepts

- **Informed vs Uninformed Search**: Compare algorithms with and without domain knowledge
- **Optimization**: From exhaustive search to pruned and heuristic approaches
- **Machine Learning**: From single neurons to layered networks
- **Trade-offs**: Speed vs optimality, memory vs computation

## 🛠️ Technologies Used

- **Python**: Primary implementation language
- **Java**: Alternative implementations
- **NumPy**: Numerical computations
- **Data Structures**: Graphs, Trees, Queues, Stacks

## 📝 Notes

- All implementations are educational and focus on clarity over performance
- Some algorithms use simplified versions for demonstration
- Code includes comments in French and English for clarity

## 🤝 Contributing

Contributions, improvements, and suggestions are welcome!

## 📄 License

This project is for educational purposes. Feel free to use and modify for learning.

## 👨‍🎓 Author

Created as a Mini Project for the Artificial Intelligence course (S6)

---

**Last Updated**: January 2026

For questions or issues, please open an issue in the repository.
