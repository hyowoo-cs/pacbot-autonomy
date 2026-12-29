"""Maze graph and A* path planning for PacBot."""

import heapq
from collections import deque
from typing import Callable, Dict, Iterable, List, Optional, Tuple

Cell = Tuple[int, int]


class MazeGraph:
    """Grid maze where each open cell connects to its open neighbors."""

    def __init__(self, width: int, height: int, walls: Iterable[Cell] = ()):
        self.width = width
        self.height = height
        self.walls = set(walls)
        self.graph = self._build_graph()

    def _build_graph(self) -> Dict[Cell, List[Cell]]:
        cells = {
            (x, y)
            for x in range(self.width)
            for y in range(self.height)
            if (x, y) not in self.walls
        }
        steps = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        return {
            (x, y): [(x + dx, y + dy) for dx, dy in steps if (x + dx, y + dy) in cells]
            for x, y in cells
        }

    def a_star(
        self,
        start: Cell,
        goal: Cell,
        extra_cost: Optional[Callable[[Cell], float]] = None,
    ) -> Optional[List[Cell]]:
        """Return the cheapest path from start to goal, or None if unreachable.

        Every step costs 1 plus extra_cost(cell). extra_cost must be >= 0, so the
        Manhattan-distance heuristic never overestimates and the path is optimal.
        """
        if start not in self.graph or goal not in self.graph:
            return None

        open_heap = [(manhattan(start, goal), start)]
        came_from: Dict[Cell, Cell] = {}
        g_score = {start: 0.0}
        closed = set()

        while open_heap:
            _, current = heapq.heappop(open_heap)
            if current == goal:
                path = [current]
                while current in came_from:
                    current = came_from[current]
                    path.append(current)
                return path[::-1]
            if current in closed:
                continue
            closed.add(current)

            for neighbor in self.graph[current]:
                step = 1 + (extra_cost(neighbor) if extra_cost else 0)
                tentative = g_score[current] + step
                if tentative < g_score.get(neighbor, float("inf")):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative
                    heapq.heappush(open_heap, (tentative + manhattan(neighbor, goal), neighbor))
        return None

    def distances_from(self, sources: Iterable[Cell], limit: int) -> Dict[Cell, int]:
        """Breadth-first distance to the nearest source, for cells within limit steps."""
        dist = {s: 0 for s in sources if s in self.graph}
        queue = deque(dist)
        while queue:
            cell = queue.popleft()
            if dist[cell] == limit:
                continue
            for neighbor in self.graph[cell]:
                if neighbor not in dist:
                    dist[neighbor] = dist[cell] + 1
                    queue.append(neighbor)
        return dist


def manhattan(a: Cell, b: Cell) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
