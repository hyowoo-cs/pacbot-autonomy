"""Simple maze simulator for testing strategies."""

from src.pathfinding import MazeGraph
from src.strategy import PacBotStrategy

def run_simulation():
    # 10x10 maze with some walls
    walls = [(3, 3), (3, 4), (4, 3), (6, 6), (6, 7), (7, 6)]
    maze = MazeGraph(10, 10, walls)
    strategy = PacBotStrategy(maze)
    
    position = (0, 0)
    pellets = [(9, 9), (5, 2), (2, 8), (8, 1)]
    ghosts = [(7, 7)]
    
    print("Starting simulation...")
    for step in range(20):
        if not pellets:
            print("All pellets collected!")
            break
        
        target = strategy.choose_target(position, pellets, ghosts)
        path = maze.a_star(position, target)
        
        if path and len(path) > 1:
            position = path[1]  # Move one step
            if position in pellets:
                pellets.remove(position)
                print(f"Step {step}: Collected pellet at {position}")
            else:
                print(f"Step {step}: Moving to {position}, target {target}")
        else:
            print(f"Step {step}: No path found")
            break
    
    print(f"Final position: {position}, remaining pellets: {len(pellets)}")

if __name__ == "__main__":
    run_simulation()
