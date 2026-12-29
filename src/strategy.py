"""Target selection and ghost avoidance for PacBot."""

from typing import Iterable, List, Optional

from .pathfinding import Cell, MazeGraph, manhattan


class PacBotStrategy:
    """Choose the next pellet and the path to it.

    With avoid_ghosts=True, cells near a ghost cost more, so A* takes a longer
    but safer route. With avoid_ghosts=False, it always takes the shortest path.
    """

    def __init__(
        self,
        maze: MazeGraph,
        avoid_ghosts: bool = True,
        danger_radius: int = 4,
        danger_weight: float = 3.0,
        candidates: int = 8,
        lookahead: int = 25,
        min_safe_area: int = 25,
    ):
        self.maze = maze
        self.avoid_ghosts = avoid_ghosts
        self.danger_radius = danger_radius
        self.danger_weight = danger_weight
        self.candidates = candidates
        self.lookahead = lookahead
        self.min_safe_area = min_safe_area

    def plan(self, position: Cell, pellets: Iterable[Cell], ghosts: List[Cell]) -> Optional[List[Cell]]:
        """Return the cheapest path to one of the closest pellets."""
        near = sorted(pellets, key=lambda p: (manhattan(position, p), p))[: self.candidates]
        cost = self._ghost_cost(ghosts) if self.avoid_ghosts else (lambda cell: 0.0)

        best, best_cost = None, float("inf")
        for pellet in near:
            path = self.maze.a_star(position, pellet, cost)
            if path:
                total = sum(1 + cost(cell) for cell in path[1:])
                if total < best_cost:
                    best, best_cost = path, total
        return best

    def next_move(self, position: Cell, pellets: Iterable[Cell], ghosts: List[Cell]) -> Cell:
        """Return the next cell: follow the plan, but escape if it leads into a trap."""
        path = self.plan(position, pellets, ghosts)
        planned = path[1] if path and len(path) > 1 else position
        if not self.avoid_ghosts:
            return planned

        ghost_dist = self.maze.distances_from(ghosts, self.lookahead + 1)
        if self._safe_area(planned, ghost_dist) >= self.min_safe_area:
            return planned
        moves = [planned, position] + self.maze.graph[position]
        return max(moves, key=lambda cell: self._safe_area(cell, ghost_dist))

    def _safe_area(self, start: Cell, ghost_dist: dict) -> int:
        """Count cells the robot can reach before any ghost, within lookahead steps."""
        far = self.lookahead + 2
        if ghost_dist.get(start, far) <= 1:
            return 0
        seen, frontier = {start}, [start]
        for step in range(1, self.lookahead + 1):
            following = []
            for cell in frontier:
                for neighbor in self.maze.graph[cell]:
                    # The robot has already used one move to reach start.
                    if neighbor not in seen and ghost_dist.get(neighbor, far) > step + 1:
                        seen.add(neighbor)
                        following.append(neighbor)
            frontier = following
        return len(seen)

    def _ghost_cost(self, ghosts: List[Cell]):
        # Use distance along corridors, not straight-line distance: a ghost
        # behind a wall is not an immediate threat.
        dist = self.maze.distances_from(ghosts, self.danger_radius)

        def cost(cell: Cell) -> float:
            if cell not in dist:
                return 0.0
            return self.danger_weight * (self.danger_radius + 1 - dist[cell])

        return cost
