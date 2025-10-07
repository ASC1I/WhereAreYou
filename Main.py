from Ship import Ship
from Baseline import baseline_strategy
from Efficiency import hill_climbing, give_bot_map, generate_sd_lookup_table
import random
import numpy as np
import time 

MAX_ITERATIONS = 100000

if __name__ == "__main__":
    ship = Ship(100)
    print(ship.map)
    target_cell = random.choice(ship.dead_ends)
    print(target_cell)
    init_bot_locations = ship.open_cells
    
    directions = [
    [(0, -1)],
    [(0, 1)],
    [(-1, 0)],
    [(1, 0)],
    [(0, 1), (0, -1)],
    [(0, 1), (-1, 0)],
    [(0, 1), (1, 0)],
    [(0, -1), (0, 1)],
    [(0, -1), (0, -1)],
    [(0, -1), (-1, 0)],
    [(0, -1), (1, 0)],
    [(-1, 0), (0, 1)],
    [(-1, 0), (0, -1)],
    [(-1, 0), (-1, 0)],
    [(-1, 0), (1, 0)],
    [(1, 0), (0, 1)],
    [(1, 0), (0, -1)],
    [(1, 0), (-1, 0)],
    [(1, 0), (1, 0)]]

    # directions = [[(0, -1)], [(0, 1)], [(-1, 0)], [(1, 0)]]

    lookup_table = generate_sd_lookup_table(ship, init_bot_locations, target_cell)
    start_time_eff = time.perf_counter()
    efficency_solution, obj_function_results, x = hill_climbing(ship, lookup_table, directions, MAX_ITERATIONS)
    end_time_eff = time.perf_counter()
    print(give_bot_map(x, ship.size, target_cell))
    print(len(x))
    print(f"Efficiency Soltuion # Of Moves: {len(efficency_solution)}")
    # print(f"Efficiency Solution # Of Moves: {len(np.concatenate(np.array(efficency_solution, dtype=object)))}")
    print(f"Converged with final objective function result: {obj_function_results[-85:]}")
    print(f"Time Elapsed: {end_time_eff - start_time_eff:.6f}")



    start_time_bl = time.perf_counter()
    baseline_solution, baseline_moves, baseline_locations = baseline_strategy(ship, target_cell, init_bot_locations)
    end_time_bl = time.perf_counter()
    print(f"Baseline Locations {baseline_locations}")
    print(f"Baseline Solution # Of Moves: {baseline_moves}")
    print(f"Time Elapsed: {end_time_bl - start_time_bl:.6f}")

