"""Tests for A* path planning."""

import random

from src.pathfinding import MazeGraph
from src.simulator import generate_maze


def test_open_maze_path_is_shortest():
    path = MazeGraph(5, 5).a_star((0, 0), (4, 4))
    assert path[0] == (0, 0) and path[-1] == (4, 4)
    assert len(path) == 9


def test_goes_around_a_wall():
    maze = MazeGraph(5, 5, [(1, y) for y in range(4)])
    path = maze.a_star((0, 0), (2, 0))
    assert (1, 4) in path
    assert len(path) == 11


def test_returns_none_when_blocked():
    maze = MazeGraph(5, 5, [(1, y) for y in range(5)])
    assert maze.a_star((0, 2), (2, 2)) is None


def test_start_or_goal_inside_wall():
    maze = MazeGraph(3, 3, [(1, 1)])
    assert maze.a_star((1, 1), (0, 0)) is None
    assert maze.a_star((0, 0), (1, 1)) is None


def test_matches_breadth_first_search_on_random_mazes():
    for seed in range(20):
        rng = random.Random(seed)
        maze = generate_maze(rng)
        start, goal = rng.sample(sorted(maze.graph), 2)
        expected = maze.distances_from([start], limit=10_000)[goal]
        assert len(maze.a_star(start, goal)) - 1 == expected


def test_extra_cost_changes_the_route():
    maze = MazeGraph(3, 3)
    path = maze.a_star((0, 0), (2, 0), lambda c: 10 if c == (1, 0) else 0)
    assert (1, 0) not in path
