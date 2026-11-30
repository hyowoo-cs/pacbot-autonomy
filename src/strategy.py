"""High-level strategy for PacBot competition."""

from typing import List, Tuple, Dict
from .pathfinding import MazeGraph

class PacBotStrategy:
    def __init__(self, maze: MazeGraph):
        self.maze = maze
    
    def choose_target(
        self,
        position: Tuple[int, int],
        pellets: List[Tuple[int, int]],
        ghosts: List[Tuple[int, int]],
        power_pellets: List[Tuple[int, int]] = None
    ) -> Tuple[int, int]:
        """Select next target based on distance and ghost proximity."""
        if not pellets:
            return position
        
        # Prefer power pellets if ghosts are close
        if power_pellets and self._ghosts_nearby(position, ghosts, threshold=5):
            return min(power_pellets, key=lambda p: self._manhattan(position, p))
        
        # Otherwise go for nearest safe pellet
        safe_pellets = [p for p in pellets if not self._ghosts_nearby(p, ghosts, threshold=3)]
        candidates = safe_pellets if safe_pellets else pellets
        return min(candidates, key=lambda p: self._manhattan(position, p))
    
    def _manhattan(self, a: Tuple[int, int], b: Tuple[int, int]) -> int:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    def _ghosts_nearby(self, pos: Tuple[int, int], ghosts: List[Tuple[int, int]], threshold: int) -> bool:
        return any(self._manhattan(pos, g) <= threshold for g in ghosts)
