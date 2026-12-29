"""Tests for ghost avoidance and the simulator."""

import random

from src.pathfinding import MazeGraph
from src.simulator import HEIGHT, WIDTH, generate_maze, run_game
from src.strategy import PacBotStrategy


def test_avoids_ghost_on_the_short_route():
    # A ring: the pellet is 4 steps away past the ghost, 8 steps the other way.
    maze = MazeGraph(4, 4, [(1, 1), (2, 1), (1, 2), (2, 2)])
    start, pellet, ghost = (0, 0), (3, 1), (2, 0)
    plain = PacBotStrategy(maze, avoid_ghosts=False).plan(start, [pellet], [ghost])
    safe = PacBotStrategy(maze).plan(start, [pellet], [ghost])
    assert ghost in plain
    assert ghost not in safe


def test_does_not_step_next_to_a_ghost_when_it_can_escape():
    maze = MazeGraph(9, 1)
    assert PacBotStrategy(maze).next_move((4, 0), [(8, 0)], [(6, 0)]) != (5, 0)


def test_generated_maze_is_connected_and_symmetric():
    for seed in range(10):
        maze = generate_maze(random.Random(seed))
        cells = set(maze.graph)
        assert len(maze.distances_from([(1, 1)], limit=10_000)) == len(cells)
        assert {(WIDTH - 1 - x, y) for x, y in cells} == cells
        assert all(0 < x < WIDTH - 1 and 0 < y < HEIGHT - 1 for x, y in cells)
        assert all(len(n) >= 2 for n in maze.graph.values())


def test_games_are_reproducible():
    assert run_game(3, True) == run_game(3, True)


def test_collects_every_pellet_without_ghosts():
    assert run_game(1, True, n_ghosts=0).cleared
