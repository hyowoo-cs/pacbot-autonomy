"""Compare ghost-aware A* with shortest-path A* on the same random mazes."""

import argparse
import statistics
import time
from functools import partial
from multiprocessing import Pool

from .simulator import run_game


def timed_game(seed: int, avoid_ghosts: bool):
    start = time.process_time()
    result = run_game(seed, avoid_ghosts)
    return result, time.process_time() - start


def summarize(avoid_ghosts: bool, games: int) -> dict:
    with Pool() as pool:
        rows = pool.map(partial(timed_game, avoid_ghosts=avoid_ghosts), range(games))
    results = [r for r, _ in rows]
    return {
        "pellets": 100 * statistics.mean(r.collected / r.total for r in results),
        "steps": statistics.mean(r.steps for r in results),
        "cleared": sum(r.cleared for r in results),
        "caught": sum(r.caught for r in results),
        "ms": 1000 * sum(t for _, t in rows) / sum(r.steps for r in results),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--games", type=int, default=500)
    games = parser.parse_args().games
    print(f"{games} games per strategy, 4 ghosts, one life")
    for name, avoid in [("shortest path", False), ("ghost-aware", True)]:
        s = summarize(avoid, games)
        print(f"{name:14} pellets {s['pellets']:5.1f}%  mean steps {s['steps']:6.1f}  "
              f"cleared {s['cleared']}  caught {s['caught']}  {s['ms']:.2f} ms/step")


if __name__ == "__main__":
    main()
