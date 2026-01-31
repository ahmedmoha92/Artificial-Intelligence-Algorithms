from collections import deque

graph = {
    'S': [('B', 2), ('C', 1), ('D', 10)],
    'B': [('E', 7)],
    'C': [('G', 15)],
    'D': [],
    'E': [('F', 1), ('G', 2)],
    'F': [('G', 3)],
    'G': []
}

def bfs_with_cost(graph, start, goal):
    
    visited = set()  
    queue = deque()

    queue.append((start, [start], 0))
    visited.add(start)

    while queue:
        node, path, total_cost = queue.popleft() 

        if node == goal:
            print(f"Path: {' -> '.join(path)}, Total Cost: {total_cost}")
            return True

        for neighbor, cost in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor], total_cost + cost))

    print(f"No path found from {start} to {goal}.")
    return False

print("BFS with Path Cost (Goal: 'G')")
bfs_with_cost(graph, 'S', 'G')