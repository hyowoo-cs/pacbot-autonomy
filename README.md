# PacBot Autonomy

[![CI](https://github.com/hyowoo-cs/pacbot-autonomy/actions/workflows/ci.yml/badge.svg)](https://github.com/hyowoo-cs/pacbot-autonomy/actions/workflows/ci.yml)

Pathfinding and decision-making code I wrote as a member of the **Columbia University Robotics Club (CURC) PacBot software team**. PacBot is an intercollegiate competition in which a small autonomous robot navigates a physical Pac-Man maze, collects pellets, and avoids ghosts.

> This repository holds my own software contributions. The team's full competition codebase is maintained separately by CURC.

## Results

500 random 28x31 mazes, 4 ghosts, one life. Both strategies play the same mazes from the same starting positions.

| Strategy | Pellets collected | Mazes cleared | Time per move |
|---|---:|---:|---:|
| Shortest path (A*, ignores ghosts) | 13.4% | 0 / 500 | 0.5 ms |
| Ghost-aware (A* with danger costs and trap escape) | **69.2%** | **145 / 500** | 1.1 ms |

Settings were tuned on separate mazes (seeds 10000 to 10059), not on these 500.

## How it works

1. **Path planning:** A* finds the cheapest path. Cells near a ghost cost more, measured along corridors, so the robot takes a longer but safer route.
2. **Target choice:** it compares paths to the 8 nearest pellets and picks the cheapest one.
3. **Trap escape:** before each move, it counts the cells it can reach before any ghost. If too few are left, it moves to the neighbor with the most safe space instead.

## Files

| File | Purpose |
|---|---|
| `src/pathfinding.py` | Maze graph, A*, and breadth-first distances |
| `src/strategy.py` | Target choice, ghost costs, and trap escape |
| `src/simulator.py` | Random maze generator, ghosts, and game loop |
| `src/benchmark.py` | Compares the two strategies |
| `tests/` | Unit tests, including A* checked against breadth-first search |

## Run

```bash
pip install -r requirements.txt
python -m pytest -q
python -m src.benchmark --games 50
```

## Limits and next steps

- These are simulator results, not results on the physical robot. The mazes are random, not the official competition map, and the ghosts use a simple chase-or-wander rule.
- There are no power pellets yet.
- Next: connect to the competition game state and compare with the policies from the team's reinforcement-learning work.

Developed with help from AI coding tools.
