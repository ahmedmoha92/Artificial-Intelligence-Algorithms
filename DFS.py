graph = {
    'S': [('B', 2), ('C', 1), ('D', 10)],
    'B': [('E', 7)],
    'C': [('G', 15)],
    'D': [],
    'E': [('F', 1), ('G', 2)],
    'F': [('G', 3)],
    'G': []
}

def dfs(visited, graph, node, goal, path=None, total_cost=0):
    if path is None:
        path = []

    if node == goal:  
        path.append(node)
        print(f"Path: {' -> '.join(path)}, Total Cost: {total_cost}")
        return True

    if node not in visited:
        visited.add(node)
        path.append(node)

        for neighbor, cost in graph[node]: 
            if dfs(visited, graph, neighbor, goal, path.copy(), total_cost + cost):
                return True  

    return False  

print("Following is the Depth-First Search with Path Cost")
dfs(set(), graph, 'S', 'G')