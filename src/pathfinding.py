"""Grid pathfinding with BFS, DFS and A*.

A grid is a list of strings:
    S = start, G = goal, # = wall, . = empty cell

Each search returns a PathResult with the path (a list of (row, col)
cells from start to goal, or None if the goal is blocked) and the
order in which cells were visited. Returning the data instead of
printing it keeps the algorithms easy to test.
"""

import heapq
from collections import deque
from dataclasses import dataclass

SAMPLE_GRID = [
    "S....#....",
    ".##..#.#..",
    ".#...#.#..",
    ".#.###.#..",
    ".#.....#..",
    ".#####.#..",
    ".......#G.",
]


@dataclass
class PathResult:
    path: list | None      # [(row, col), ...] or None if unreachable
    visited: list          # cells in the order the search visited them


def parse_grid(lines):
    """Check a grid and return (grid, start, goal)."""
    grid = [line.rstrip("\n") for line in lines if line.strip() != ""]
    if not grid:
        raise ValueError("grid is empty")
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("all grid rows must have the same length")
    start = goal = None
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell not in "SG#.":
                raise ValueError(f"unknown grid character: {cell!r}")
            if cell == "S":
                if start is not None:
                    raise ValueError("grid has more than one start (S)")
                start = (row_index, col_index)
            if cell == "G":
                if goal is not None:
                    raise ValueError("grid has more than one goal (G)")
                goal = (row_index, col_index)
    if start is None or goal is None:
        raise ValueError("grid needs one S (start) and one G (goal)")
    return grid, start, goal


def _neighbors(grid, cell):
    row, col = cell
    # Fixed order (up, down, left, right) so runs are repeatable.
    for next_row, next_col in (
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1),
    ):
        if 0 <= next_row < len(grid) and 0 <= next_col < len(grid[0]):
            if grid[next_row][next_col] != "#":
                yield (next_row, next_col)


def _build_path(previous, start, goal):
    path = [goal]
    while path[-1] != start:
        path.append(previous[path[-1]])
    path.reverse()
    return path


def bfs_path(grid, start, goal):
    """Breadth-first search. Explores level by level, so the first
    path it finds is a shortest path (in number of steps)."""
    queue = deque([start])
    previous = {start: None}
    visited = []
    while queue:
        cell = queue.popleft()
        visited.append(cell)
        if cell == goal:
            return PathResult(_build_path(previous, start, goal), visited)
        for neighbour in _neighbors(grid, cell):
            if neighbour not in previous:
                previous[neighbour] = cell
                queue.append(neighbour)
    return PathResult(None, visited)


def dfs_path(grid, start, goal):
    """Depth-first search. Goes as deep as it can first, so the path
    it finds is valid but usually not the shortest."""
    stack = [start]
    previous = {start: None}
    visited = []
    while stack:
        cell = stack.pop()
        visited.append(cell)
        if cell == goal:
            return PathResult(_build_path(previous, start, goal), visited)
        for neighbour in _neighbors(grid, cell):
            if neighbour not in previous:
                previous[neighbour] = cell
                stack.append(neighbour)
    return PathResult(None, visited)


def astar_path(grid, start, goal):
    """A* search: like Dijkstra, but a Manhattan-distance guess of
    the remaining distance guides it towards the goal."""
    def heuristic(cell):
        return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

    counter = 0
    heap = [(heuristic(start), counter, start)]
    previous = {start: None}
    cost_so_far = {start: 0}
    visited = []
    while heap:
        _estimate, _counter, cell = heapq.heappop(heap)
        if cell in visited:
            continue
        visited.append(cell)
        if cell == goal:
            return PathResult(_build_path(previous, start, goal), visited)
        for neighbour in _neighbors(grid, cell):
            new_cost = cost_so_far[cell] + 1
            if neighbour not in cost_so_far or new_cost < cost_so_far[neighbour]:
                cost_so_far[neighbour] = new_cost
                previous[neighbour] = cell
                counter += 1
                heapq.heappush(
                    heap, (new_cost + heuristic(neighbour), counter, neighbour)
                )
    return PathResult(None, visited)


PATHFINDING_ALGORITHMS = {
    "bfs": bfs_path,
    "dfs": dfs_path,
    "astar": astar_path,
}


def render_grid(grid, path=None, visited=None):
    """Draw the grid with the path marked * and visited cells as o."""
    path_cells = set(path or [])
    visited_cells = set(visited or [])
    lines = []
    for row_index, row in enumerate(grid):
        drawn = []
        for col_index, cell in enumerate(row):
            position = (row_index, col_index)
            if cell in "SG#":
                drawn.append(cell)
            elif position in path_cells:
                drawn.append("*")
            elif position in visited_cells:
                drawn.append("o")
            else:
                drawn.append(".")
        lines.append("".join(drawn))
    return "\n".join(lines)
