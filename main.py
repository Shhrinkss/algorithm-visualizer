"""Command-line entry point for the algorithm visualizer.

Examples:
    python main.py sort --algorithm bubble --values 5,2,8,1 --delay 0
    python main.py sort --algorithm quick --size 10 --seed 7 --delay 0.2
    python main.py path --algorithm astar
    python main.py path --algorithm bfs --grid-file sample_grid.txt
"""

import argparse
import random
import sys
import time

from src.pathfinding import PATHFINDING_ALGORITHMS, SAMPLE_GRID, parse_grid, render_grid
from src.sorting_visualizer import SORTING_ALGORITHMS, render_bars


def parse_values(text):
    """Turn '5,2,8,1' (spaces also work) into a list of ints."""
    parts = text.replace(",", " ").split()
    try:
        values = [int(part) for part in parts]
    except ValueError:
        raise argparse.ArgumentTypeError(
            "values must be whole numbers, for example --values 5,2,8,1"
        )
    if not values:
        raise argparse.ArgumentTypeError("values must not be empty")
    if any(value < 0 for value in values):
        raise argparse.ArgumentTypeError("values must not be negative (bars)")
    return values


def normalise_path_algorithm(text):
    # Accept a* as a friendlier spelling of astar.
    name = text.lower().replace("a*", "astar")
    if name not in PATHFINDING_ALGORITHMS:
        raise argparse.ArgumentTypeError(
            "algorithm must be one of: bfs, dfs, astar (or a*)"
        )
    return name


def run_sort(args):
    if args.values is not None:
        values = args.values
    else:
        rng = random.Random(args.seed)
        values = [rng.randint(1, 30) for _ in range(args.size)]

    steps = SORTING_ALGORITHMS[args.algorithm](values)
    print(f"{args.algorithm} sort: {values}")
    for index, step in enumerate(steps, start=1):
        print(f"\nStep {index}/{len(steps)}: {step}")
        print(render_bars(step))
        if args.delay > 0 and index < len(steps):
            time.sleep(args.delay)
    print(f"\nSorted: {steps[-1]}")
    return 0


def run_path(args):
    if args.grid_file:
        with open(args.grid_file, encoding="utf-8") as grid_file:
            lines = grid_file.readlines()
    else:
        lines = SAMPLE_GRID
    grid, start, goal = parse_grid(lines)

    result = PATHFINDING_ALGORITHMS[args.algorithm](grid, start, goal)
    print(f"{args.algorithm} pathfinding")
    print("S = start, G = goal, # = wall, * = path, o = visited")
    print()
    print(render_grid(grid, path=result.path, visited=result.visited))
    print()
    print(f"Visited cells: {len(result.visited)}")
    if result.path is None:
        print("No path found - the goal is blocked by walls.")
    else:
        print(f"Path length: {len(result.path)} cells "
              f"({len(result.path) - 1} steps)")
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        description="Visualise sorting and grid pathfinding in the terminal.",
        epilog="Example: python main.py sort --algorithm bubble "
               "--values 5,2,8,1 --delay 0",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    sort_parser = subparsers.add_parser("sort", help="visualise a sorting algorithm")
    sort_parser.add_argument(
        "--algorithm",
        choices=sorted(SORTING_ALGORITHMS),
        default="bubble",
        help="sorting algorithm to use (default: bubble)",
    )
    sort_parser.add_argument(
        "--values",
        type=parse_values,
        default=None,
        help="comma-separated values, for example 5,2,8,1",
    )
    sort_parser.add_argument(
        "--size",
        type=int,
        default=10,
        help="number of random values if --values is not given (default: 10)",
    )
    sort_parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="random seed, so the same --size gives the same values",
    )
    sort_parser.add_argument(
        "--delay",
        type=float,
        default=0.3,
        help="seconds to wait between steps; use 0 for no waiting (default: 0.3)",
    )
    sort_parser.set_defaults(func=run_sort)

    path_parser = subparsers.add_parser("path", help="visualise grid pathfinding")
    path_parser.add_argument(
        "--algorithm",
        type=normalise_path_algorithm,
        default="bfs",
        help="pathfinding algorithm: bfs, dfs or astar (default: bfs)",
    )
    path_parser.add_argument(
        "--grid-file",
        default=None,
        help="text file with S, G, # and . characters "
             "(default: the built-in sample grid)",
    )
    path_parser.set_defaults(func=run_path)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "size", 1) < 1:
        parser.error("--size must be at least 1")
    if getattr(args, "delay", 0) < 0:
        parser.error("--delay must not be negative")
    try:
        return args.func(args)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
