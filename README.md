# Algorithm Visualizer (terminal)

A small command-line visualizer I made while learning algorithms.
Sorting is drawn as bars in the terminal, step by step, and grid
pathfinding shows the route it found through walls. Seeing the steps
made bubble sort and A* much easier for me to understand than only
reading the code.

Everything uses only the Python standard library — no GUI, no extra
packages needed to run it.

## Features

**Sorting visualizer**

- Algorithms: bubble, insertion, merge and quick sort
- Draws each step as ASCII/block bars in the terminal
- Give your own values with `--values`, or generate random ones
  with `--size` (add `--seed` to get the same values every run)
- `--delay` controls the pause between steps; `--delay 0` prints
  everything at once

**Grid pathfinding visualizer**

- Algorithms: BFS, DFS and A* (you can also type `a*`)
- Runs on a built-in sample grid, or your own grid file
  (`S` = start, `G` = goal, `#` = wall, `.` = empty)
- Marks the final path with `*` and visited cells with `o`, and
  prints how many cells were visited and how long the path is

One design choice: the algorithms themselves do not print anything.
The sorting functions return a list of snapshots and the pathfinding
functions return the path plus the visited order. The CLI only draws
what they return, which also makes the algorithms easy to test.

## Setup

You need Python 3.10 or newer. There are no runtime dependencies.
The tests use pytest:

```bash
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Sort your own values, with no waiting between steps:

```bash
python main.py sort --algorithm bubble --values 5,2,8,1 --delay 0
```

Sort 10 random values with quick sort, pausing briefly each step
(the same seed gives the same values, which helps while comparing
algorithms):

```bash
python main.py sort --algorithm quick --size 10 --seed 7 --delay 0.2
```

Run pathfinding on the sample grid, or on your own grid file:

```bash
python main.py path --algorithm astar
python main.py path --algorithm bfs --grid-file sample_grid.txt
python main.py --help
```

## Sample output

```text
$ python main.py sort --algorithm bubble --values 5,2,8,1 --delay 0
bubble sort: [5, 2, 8, 1]

Step 1/5: [5, 2, 8, 1]
  5 | █████
  2 | ██
  8 | ████████
  1 | █

...

Step 5/5: [1, 2, 5, 8]
  1 | █
  2 | ██
  5 | █████
  8 | ████████

Sorted: [1, 2, 5, 8]
```

```text
$ python main.py path --algorithm astar
astar pathfinding
S = start, G = goal, # = wall, * = path, o = visited

S***o#***.
o##*o#*#*.
o#**o#*#*.
o#*###*#*.
o#*****#*.
o#####o#*.
ooooooo#G.

Visited cells: 41
Path length: 25 cells (24 steps)
```

On this grid BFS finds the same shortest path but visits 46 cells,
and DFS visits 43 cells with a longer path (31 cells). Comparing
those numbers is the main thing I built this for.

## Running the tests

```bash
python -m pytest
```

The tests check that every sorting algorithm ends sorted (including
empty lists and duplicates), that pathfinding finds a valid route
around walls and reports no path when the goal is blocked, that
A*'s path is not longer than BFS's on the sample grid, and that the
CLI commands run.

## Project structure

```text
algorithm-visualizer/
├── main.py                     # command-line interface
├── sample_grid.txt             # example grid for --grid-file
├── src/
│   ├── __init__.py
│   ├── pathfinding.py          # BFS, DFS, A*, grid parsing/drawing
│   └── sorting_visualizer.py   # sorting steps + bar drawing
├── tests/
│   ├── conftest.py
│   ├── test_cli.py
│   ├── test_pathfinding.py
│   └── test_sorting_visualizer.py
├── LICENSE
├── README.md
└── requirements.txt
```

## Author

Rinku Kumawat — second-year BCA student at Avantika University, Ujjain.
I am learning Python and DSA, and this is one of my practice projects.
