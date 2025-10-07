from Ship import Ship
from Baseline import baseline_strategy
from Efficiency import hill_climbing, give_bot_map, generate_sd_lookup_table
import random
import numpy as np
import time 

if __name__ == "__main__":
    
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

    efficiency_computation_times = []
    baseline_computation_times = []
    for i in range(0, 10):
        ship = Ship(100)
        target_cell = random.choice(ship.dead_ends)
        init_bot_locations = ship.open_cells
        
        lookup_table = generate_sd_lookup_table(ship, init_bot_locations, target_cell)
        start_time_eff = time.perf_counter()
        efficency_solution, obj_function_results, x = hill_climbing(ship, lookup_table, directions)
        end_time_eff = time.perf_counter()
        efficiency_computation_times.append(end_time_eff - start_time_eff)

        start_time_eff = time.perf_counter()
        baseline_solution, baseline_moves, baseline_locations = baseline_strategy(ship, target_cell, init_bot_locations)
        end_time_eff = time.perf_counter()
        baseline_computation_times.append(end_time_eff - start_time_eff)
        print(f"Iteration {i} Finished")

    print(efficiency_computation_times)
    print(f"Mean efficiency computation time: {sum(efficiency_computation_times) / len(efficiency_computation_times)}")

    print(baseline_computation_times)
    print(f"Mean baseline computation time: {sum(baseline_computation_times) / len(baseline_computation_times)}")


