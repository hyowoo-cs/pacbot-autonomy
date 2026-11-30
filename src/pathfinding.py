"""Maze pathfinding utilities for PacBot."""

import heapq
from typing import List, Tuple, Dict, Optional

class MazeGraph:
    def __init__(self, width: int, height: int, walls: List[Tuple[int, int]] = None):
        self.width = width
        self.height = height
        self.walls = set(walls or [])
        self.graph = self._build_graph()
    
    def _build_graph(self) -> Dict[Tuple[int, int], List[Tuple[int, int]]]:
        graph = {}
        for x in range(self.width):
            for y in range(self.height):
                if (x, y) in self.walls:
                    continue
                neighbors = []
                for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height and (nx, ny) not in self.walls:
                        neighbors.append((nx, ny))
                graph[(x, y)] = neighbors
        return graph
    
    def a_star(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Optional[List[Tuple[int, int]]]:
        """A* pathfinding. Returns path or None if unreachable."""
        if start not in self.graph or goal not in self.graph:
            return None
        
        def heuristic(a, b):
            return abs(a[0] - b[0]) + abs(a[1] - b[1])
        
        open_set = [(0, start)]
        came_from = {}
        g_score = {start: 0}
        
        while open_set:
            _, current = heapq.heappop(open_set)
            if current == goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                return path[::-1]
            
            for neighbor in self.graph.get(current, []):
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f = tentative_g + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f, neighbor))
        return None
