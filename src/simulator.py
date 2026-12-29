"""Offline Pac-Man-style simulator for comparing strategies.

The maze is a randomly generated 28x31 grid (the classic arcade grid size), not
the official competition map, and ghosts follow a simple chase-or-wander rule.
"""

import random
from dataclasses import dataclass
from typing import List

from .pathfinding import Cell, MazeGraph, manhattan
from .strategy import PacBotStrategy

WIDTH, HEIGHT = 28, 31


def generate_maze(rng: random.Random) -> MazeGraph:
    """Generate a left-right symmetric maze with no dead ends."""
    half = WIDTH // 2
    nodes = [(x, y) for x in range(1, half, 2) for y in range(1, HEIGHT, 2)]
    node_set, open_cells = set(nodes), {nodes[0]}

    def links(node):
        x, y = node
        steps = [(2, 0), (-2, 0), (0, 2), (0, -2)]
        return [((x + dx, y + dy), (x + dx // 2, y + dy // 2))
                for dx, dy in steps if (x + dx, y + dy) in node_set]

    stack = [nodes[0]]
    while stack:
        choices = [(n, w) for n, w in links(stack[-1]) if n not in open_cells]
        if not choices:
            stack.pop()
            continue
        node, wall = rng.choice(choices)
        open_cells |= {node, wall}
        stack.append(node)

    for node in nodes:  # open one more wall at every dead end
        closed = [w for _, w in links(node) if w not in open_cells]
        if len(links(node)) - len(closed) == 1 and closed:
            open_cells.add(rng.choice(closed))

    open_cells |= {(WIDTH - 1 - x, y) for x, y in open_cells}
    walls = {(x, y) for x in range(WIDTH) for y in range(HEIGHT)} - open_cells
    return MazeGraph(WIDTH, HEIGHT, walls)


class Ghost:
    """Never reverses unless forced; chases with probability `chase`, else wanders."""

    def __init__(self, position: Cell, chase: float, rng: random.Random):
        self.position, self.previous = position, position
        self.chase, self.rng = chase, rng

    def move(self, maze: MazeGraph, robot: Cell) -> None:
        options = [c for c in maze.graph[self.position] if c != self.previous]
        options = options or maze.graph[self.position]
        if self.rng.random() < self.chase:
            target = min(options, key=lambda c: manhattan(c, robot))
        else:
            target = self.rng.choice(options)
        self.previous, self.position = self.position, target


@dataclass
class Result:
    collected: int
    total: int
    steps: int
    caught: bool

    @property
    def cleared(self) -> bool:
        return self.collected == self.total


def run_game(seed: int, avoid_ghosts: bool, n_ghosts: int = 4, chase: float = 0.5,
             max_steps: int = 2000) -> Result:
    """Play one game with one life. The same seed gives the same maze and start."""
    rng = random.Random(seed)
    maze = generate_maze(rng)
    robot: Cell = (1, HEIGHT - 2)
    far = sorted(c for c in maze.graph if manhattan(c, robot) >= 15)
    ghosts: List[Ghost] = [Ghost(rng.choice(far), chase, rng) for _ in range(n_ghosts)]
    pellets = set(maze.graph) - {robot}
    total = len(pellets)
    strategy = PacBotStrategy(maze, avoid_ghosts=avoid_ghosts)

    for step in range(1, max_steps + 1):
        before = robot
        robot = strategy.next_move(robot, pellets, [g.position for g in ghosts])
        if any(g.position == robot for g in ghosts):
            return Result(total - len(pellets), total, step, True)
        pellets.discard(robot)
        if not pellets:
            return Result(total, total, step, False)
        for ghost in ghosts:
            old = ghost.position
            ghost.move(maze, robot)
            if ghost.position == robot or (ghost.position == before and old == robot):
                return Result(total - len(pellets), total, step, True)
    return Result(total - len(pellets), total, max_steps, False)
