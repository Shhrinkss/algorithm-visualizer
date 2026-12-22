import pytest

from src.pathfinding import (
    PATHFINDING_ALGORITHMS,
    SAMPLE_GRID,
    parse_grid,
    render_grid,
)

WALLED_GRID = [
    "S.#..",
    "..#..",
    "..#.G",
    "..#..",
    ".....",
]

BLOCKED_GRID = [
    "S#G",
    ".#.",
    ".#.",
]


def check_path_is_valid(grid, path, start, goal):
    assert path[0] == start
    assert path[-1] == goal
    for row, col in path:
        assert grid[row][col] != "#"
    for (row1, col1), (row2, col2) in zip(path, path[1:]):
        # Each step moves exactly one cell up/down/left/right.
        assert abs(row1 - row2) + abs(col1 - col2) == 1


@pytest.mark.parametrize("algorithm", PATHFINDING_ALGORITHMS.values())
def test_finds_path_around_walls(algorithm):
    grid, start, goal = parse_grid(WALLED_GRID)
    result = algorithm(grid, start, goal)
    assert result.path is not None
    check_path_is_valid(grid, result.path, start, goal)
    assert start in result.visited


@pytest.mark.parametrize("algorithm", PATHFINDING_ALGORITHMS.values())
def test_blocked_goal_returns_no_path(algorithm):
    grid, start, goal = parse_grid(BLOCKED_GRID)
    result = algorithm(grid, start, goal)
    assert result.path is None
    assert result.visited  # it still explored what it could reach


def test_astar_path_not_longer_than_bfs_on_sample():
    grid, start, goal = parse_grid(SAMPLE_GRID)
    bfs_result = PATHFINDING_ALGORITHMS["bfs"](grid, start, goal)
    astar_result = PATHFINDING_ALGORITHMS["astar"](grid, start, goal)
    assert bfs_result.path is not None
    assert astar_result.path is not None
    assert len(astar_result.path) <= len(bfs_result.path)
    check_path_is_valid(grid, astar_result.path, start, goal)


def test_sample_grid_file_matches_builtin():
    import os

    path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "sample_grid.txt",
    )
    with open(path, encoding="utf-8") as grid_file:
        grid, _start, _goal = parse_grid(grid_file.readlines())
    assert grid == SAMPLE_GRID


def test_parse_grid_rejects_bad_grids():
    with pytest.raises(ValueError):
        parse_grid(["S..", ".."])       # rows of different lengths
    with pytest.raises(ValueError):
        parse_grid(["S..", "..."])      # no goal
    with pytest.raises(ValueError):
        parse_grid(["SSG"])             # two starts
    with pytest.raises(ValueError):
        parse_grid(["SxG"])             # unknown character


def test_render_grid_marks_path():
    grid, start, goal = parse_grid(["S.G"])
    result = PATHFINDING_ALGORITHMS["bfs"](grid, start, goal)
    assert render_grid(grid, result.path, result.visited) == "S*G"
