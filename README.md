# PacBot Autonomy

[![CI](https://github.com/hyowoo-cs/pacbot-autonomy/actions/workflows/ci.yml/badge.svg)](https://github.com/hyowoo-cs/pacbot-autonomy/actions/workflows/ci.yml)

Pathfinding and decision-making code I wrote as a member of the **Columbia University Robotics Club (CURC) PacBot software team**. PacBot is an intercollegiate competition in which a small autonomous robot navigates a physical Pac-Man maze, collects pellets, and avoids ghosts.

> This repository holds my own software contributions. The team's full competition codebase is maintained separately by CURC.

## What's here

| File | Purpose |
|---|---|
| `src/pathfinding.py` | `MazeGraph` builds a graph from the maze grid; `a_star` finds shortest paths with a Manhattan-distance heuristic |
| `src/strategy.py` | `PacBotStrategy` chooses the next target pellet and steers away from nearby ghosts |
| `src/simulator.py` | Lightweight simulation loop for testing strategies offline |
| `tests/test_pathfinding.py` | Unit tests for path search (open and blocked mazes) |

## Run

```bash
pip install -r requirements.txt
pytest -q                 # run the tests
python -m src.simulator   # run a simulated game
```

## Next steps

- Connect the strategy to the competition game-state client
- Compare hand-written heuristics with learned policies from the team's reinforcement-learning work
