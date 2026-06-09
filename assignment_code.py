# ==========================
# Drone Delivery Navigation
# ==========================

import heapq
from collections import deque

# --------- Graph Definition ---------
graph = {
    'A': {'B': 2, 'C': 5, 'D': 1},
    'B': {'A': 2, 'D': 2, 'E': 3},
    'C': {'A': 5, 'D': 2, 'F': 3},
    'D': {'A': 1, 'B': 2, 'C': 2, 'E': 1, 'F': 4},
    'E': {'B': 3, 'D': 1, 'G': 2},
    'F': {'C': 3, 'D': 4, 'G': 1},
    'G': {'E': 2, 'F': 1, 'H': 3},
    'H': {'G': 3}
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 6,
    'D': 4,
    'E': 2,
    'F': 2,
    'G': 1,
    'H': 0
}

start = 'A'
goal = 'H'

# ===================================
# Depth-First Search (DFS)
# ===================================
def dfs(graph, start, goal):
    visited = set()
    nodes_expanded = 0

    def dfs_helper(node, path):
        nonlocal nodes_expanded
        visited.add(node)
        nodes_expanded += 1

        if node == goal:
            return path

        for neighbor in graph[node]:
            if neighbor not in visited:
                result = dfs_helper(neighbor, path + [neighbor])
                if result is not None:
                    return result

        return None

    final_path = dfs_helper(start, [start])
    if final_path is None:
        return {
            'path': None,
            'steps': None,
            'nodes_expanded': nodes_expanded
        }

    return {
        'path': final_path,
        'steps': len(final_path) - 1,
        'nodes_expanded': nodes_expanded
    }

# ===================================
# Breadth-First Search (BFS)
# ===================================
def bfs(graph, start, goal):
    visited = {start}
    queue = deque()
    queue.append((start, [start]))
    nodes_expanded = 0

    while queue:
        current, path = queue.popleft()
        nodes_expanded += 1

        if current == goal:
            return {
                'path': path,
                'steps': len(path) - 1,
                'nodes_expanded': nodes_expanded
            }

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return {
        'path': None,
        'steps': None,
        'nodes_expanded': nodes_expanded
    }

# ===================================
# Uniform Cost Search (UCS)
# ===================================
def ucs(graph, start, goal, battery_limit=None):
    frontier = []
    heapq.heappush(frontier, (0, start, [start]))
    best_cost = {start: 0}
    nodes_expanded = 0

    while frontier:
        cost, current, path = heapq.heappop(frontier)

        if cost > best_cost.get(current, float('inf')):
            continue

        if battery_limit is not None and cost > battery_limit:
            continue

        nodes_expanded += 1

        if current == goal:
            return {
                'path': path,
                'cost': cost,
                'nodes_expanded': nodes_expanded
            }

        for neighbor, edge_cost in graph[current].items():
            new_cost = cost + edge_cost

            if battery_limit is not None and new_cost > battery_limit:
                continue

            if new_cost < best_cost.get(neighbor, float('inf')):
                best_cost[neighbor] = new_cost
                heapq.heappush(frontier, (new_cost, neighbor, path + [neighbor]))

    return {
        'path': None,
        'cost': None,
        'nodes_expanded': nodes_expanded
    }

# ===================================
# A* Search
# ===================================
def a_star(graph, start, goal, heuristic, battery_limit=None):
    frontier = []
    heapq.heappush(frontier, (heuristic[start], 0, start, [start]))
    best_cost = {start: 0}
    nodes_expanded = 0

    while frontier:
        f_cost, g_cost, current, path = heapq.heappop(frontier)

        if g_cost > best_cost.get(current, float('inf')):
            continue

        if battery_limit is not None and g_cost > battery_limit:
            continue

        nodes_expanded += 1

        if current == goal:
            return {
                'path': path,
                'cost': g_cost,
                'nodes_expanded': nodes_expanded
            }

        for neighbor, edge_cost in graph[current].items():
            tentative_g = g_cost + edge_cost

            if battery_limit is not None and tentative_g > battery_limit:
                continue

            if tentative_g < best_cost.get(neighbor, float('inf')):
                best_cost[neighbor] = tentative_g
                tentative_f = tentative_g + heuristic[neighbor]
                heapq.heappush(frontier, (tentative_f, tentative_g, neighbor, path + [neighbor]))

    return {
        'path': None,
        'cost': None,
        'nodes_expanded': nodes_expanded

    }


def format_path(path):
    if path is None:
        return 'No feasible path'
    return ' -> '.join(path)


def print_results(name, result, include_steps=False, include_cost=False):
    print(f"{name}:")
    print(f"Path: {format_path(result['path'])}")
    if include_steps:
        print(f"Steps: {result['steps']}")
    if include_cost:
        print(f"Total Cost: {result['cost']}")
    print(f"Nodes Expanded: {result['nodes_expanded']}")
    print()

# ===================================
# Run and Compare
# ===================================
if __name__ == "__main__":
    dfs_result = dfs(graph, start, goal)
    bfs_result = bfs(graph, start, goal)
    ucs_result = ucs(graph, start, goal)
    a_star_result = a_star(graph, start, goal, heuristic)

    print("=== Drone Delivery Route Comparison ===\n")
    print_results("DFS", dfs_result, include_steps=True)
    print_results("BFS", bfs_result, include_steps=True)
    print_results("UCS", ucs_result, include_cost=True)
    print_results("A*", a_star_result, include_cost=True)

    # Optional battery constraint demo
    battery_limit = 7
    ucs_battery_result = ucs(graph, start, goal, battery_limit=battery_limit)
    a_star_battery_result = a_star(graph, start, goal, heuristic, battery_limit=battery_limit)

    print(f"=== Battery-Constrained Routes (Limit = {battery_limit}) ===\n")
    print_results("UCS (Battery)", ucs_battery_result, include_cost=True)
    print_results("A* (Battery)", a_star_battery_result, include_cost=True)