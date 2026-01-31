from queue import PriorityQueue

graph = {
    'S': [('B', 2), ('C', 1), ('D', 10)],
    'B': [('E', 7)],
    'C': [('G', 15)],
    'D': [],
    'E': [('F', 1), ('G', 2)],
    'F': [('G', 3)],
    'G': []
}

heuristic = {
    'S': 9,
    'B': 7,
    'C': 10,
    'D': 7,
    'E': 1,
    'F': 1,
    'G': 0
}

def greedy_search(graph, start, goal, heuristic):

    visited = set() 
    priority_queue = PriorityQueue() 

    priority_queue.put((heuristic[start], start, [start], 0))

    while not priority_queue.empty():
        h, node, path, total_cost = priority_queue.get()

        if node == goal:
            print(f"Path: {' -> '.join(path)}, Total Cost: {total_cost}")
            return True

        visited.add(node)

        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                priority_queue.put((heuristic[neighbor], neighbor, path + [neighbor], total_cost + cost))

    print(f"No path found from {start} to {goal}.")
    return False

print("Greedy Search (Goal: 'G')")
greedy_search(graph, 'S', 'G', heuristic)