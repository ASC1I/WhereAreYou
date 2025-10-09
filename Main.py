from Ship import Ship
from Baseline import baseline_strategy
from Efficiency import hill_climbing, generate_sd_lookup_table, generate_targetless_sd_lookup_table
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
    for i in range(0, 1):
        ship = Ship(100)
        target_cell = random.choice(ship.dead_ends)
        init_bot_locations = ship.open_cells

        print(target_cell)
        
        sdt_lookup_table = generate_sd_lookup_table(ship, target_cell)
        de_lookup_table = generate_targetless_sd_lookup_table(ship)

        print("computed tables")
        
        start_time_eff = time.time()
        efficency_solution, obj_function_results, baseline_moves, x = hill_climbing(ship, sdt_lookup_table, de_lookup_table, target_cell, directions)
        end_time_eff = time.time()
        efficiency_computation_times.append(end_time_eff - start_time_eff)

        start_time_base = time.time()
        baseline_solution, baseline_moves, baseline_locations = baseline_strategy(ship, target_cell, init_bot_locations)
        end_time_base = time.time()
        baseline_computation_times.append(end_time_base - start_time_base)
        print(f"Iteration {i} Finished")

    print(efficiency_computation_times)
    print(f"Mean efficiency computation time: {sum(efficiency_computation_times) / len(efficiency_computation_times)}")

    print(baseline_computation_times)
    print(baseline_moves)
    print(f"Mean baseline computation time: {sum(baseline_computation_times) / len(baseline_computation_times)}")


