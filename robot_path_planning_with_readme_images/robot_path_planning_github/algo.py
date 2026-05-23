from collections import deque
import heapq

# Manhattan Distance heuristic for informed search
def heuristic(a, b):
    """Calculates the estimated distance between two points."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# Get neighbors using MapServer walls
def get_neighbors(mapserver, pos):
    """Checks for open walls and returns valid neighboring coordinates."""
    r, c = pos
    cell = mapserver.getRoom(r, c)
    if cell is None: return []

    walls = cell["walls"]
    neighbors = []
    rows, cols = mapserver.getSize()

    # Directions: (dr, dc, wall_idx) for [Right, Top, Left, Down]
    directions = [
        (0, 1, 0), (-1, 0, 1), (0, -1, 2), (1, 0, 3)    
    ]

    for dr, dc, wall_idx in directions:
        if walls[wall_idx] == 0:  # If wall is open (0)
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                neighbors.append((nr, nc))

    return neighbors

# Reconstruct path from the parent dictionary
def reconstruct(parents, start, goal):
    """Traces back the path from the goal to the start using the parent map."""
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parents.get(cur)
    path.reverse()
    if not path or path[0] != start:
        return None
    return path

# BFS: FIND OBJECT (Uninformed Search for Unknown Goal)


def bfs_find_object(mapserver, start):
    """Searches the maze to locate the cell where 'found' == 1,
       and records the exploration order (layer by layer)."""

    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    explored_order = []   # 🔵 ترتيب الاستكشاف (للعرض)
    nodes = 0

    while queue:
        cur = queue.popleft()
        explored_order.append(cur)   # نسجل كل عقدة يتم استكشافها
        nodes += 1

        cell = mapserver.getRoom(cur[0], cur[1])
        if cell["found"] == 1:  # Object found
            path = reconstruct(parents, start, cur)
            return path, explored_order, nodes, cur

        for nb in get_neighbors(mapserver, cur):
            if nb not in visited:
                visited.add(nb)
                parents[nb] = cur
                queue.append(nb)

    return None, explored_order, nodes, None


# BFS shortest path (for known Start->Goal, guaranteeing optimality)
def bfs_shortest(mapserver, start, goal):
    """Finds the absolute shortest path between two known points."""
    queue = deque([start])
    visited = set([start])
    parents = {start: None}
    nodes = 0

    while queue:
        cur = queue.popleft()
        nodes += 1

        if cur == goal:
            path = reconstruct(parents, start, goal)
            return path, nodes

        for nb in get_neighbors(mapserver, cur):
            if nb not in visited:
                visited.add(nb)
                parents[nb] = cur
                queue.append(nb)

    return None, nodes

# Greedy Best First Search (Informed Search)
def greedy_shortest(mapserver, start, goal):
    """Uses Manhattan heuristic to prioritize moves towards the goal."""
    open_list = []
    heapq.heappush(open_list, (heuristic(start, goal), start))
    visited = set()
    parents = {start: None}
    nodes = 0

    while open_list:
        h, cur = heapq.heappop(open_list)
        nodes += 1

        if cur == goal:
            return reconstruct(parents, start, goal), nodes

        if cur in visited:
            continue
        visited.add(cur)

        for nb in get_neighbors(mapserver, cur):
            if nb not in visited:
                parents[nb] = cur
                heapq.heappush(open_list, (heuristic(nb, goal), nb))

    return None, nodes