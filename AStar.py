def astaralgo(start_node, stop_node):

    open_set = set([start_node]) 
    closed_set = set() 

    g = {}
    g[start_node] = 0

    parents = {}
    parents[start_node] = start_node

    while len(open_set) > 0:
        n = None
        for v in open_set:
            if n is None or g[v] + heuristic(v) < g[n] + heuristic(n):
                n = v
        if n == stop_node or Graph_nodes[n] is None:
            pass
        else:
            for m, weight in get_neighbors(n):
                if m not in open_set and m not in closed_set:
                    open_set.add(m)
                    parents[m] = n
                    g[m] = g[n] + weight
                else:
                    if g[m] > g[n] + weight:
                        g[m] = g[n] + weight
                        parents[m] = n
                        if m in closed_set:
                            closed_set.remove(m)
                            open_set.add(m)
        if n is None:
            print("Path does not exist!")
            return None
        if n == stop_node:
            path = []
            total_cost = g[n]
            while parents[n] != n:
                path.append(n)
                n = parents[n]
            path.append(start_node)
            path.reverse()

            print(f"Path found: {path}, Total Cost: {total_cost}")
            return path, total_cost
        open_set.remove(n)
        closed_set.add(n)

    print("Path does not exist!")
    return None

def get_neighbors(v):

    if v in Graph_nodes:
        return Graph_nodes[v]
    else:
        return None

def heuristic(n):

    H_dist = {
        'S': 9,
        'B': 7,
        'C': 10,
        'D': 7,
        'E': 1,
        'F': 1,
        'G': 0,
    }
    return H_dist[n]

Graph_nodes = {
    'S': [('B', 2), ('C', 1), ('D', 10)],
    'B': [('E', 7)],
    'C': [('G', 15)],
    'D': None,
    'E': [('F', 1), ('G', 2)],
    'F': [('G', 3)]
}

astaralgo('S', 'G')