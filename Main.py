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
    efficiency_computation_times_two = []
    baseline_computation_times = []
    for i in range(0, 5):
        ship = Ship(100)
        target_cell = random.choice(ship.dead_ends)
        init_bot_locations = ship.open_cells

        print(target_cell)
        print(ship.map)

        sdt_lookup_table = generate_sd_lookup_table(ship, target_cell)
        dead_ends_indices = ship.dead_ends_indices.copy()

        print("computed tables")
        
        start_time_eff = time.perf_counter()
        efficency_solution, obj_function_results, baseline_moves, x = hill_climbing(ship, sdt_lookup_table, dead_ends_indices, directions, target_cell)
        end_time_eff = time.perf_counter()
        efficiency_computation_times.append(end_time_eff - start_time_eff)


        start_time_base = time.perf_counter()
        baseline_solution, baseline_moves_two, baseline_locations = baseline_strategy(ship, init_bot_locations, target_cell)
        end_time_base = time.perf_counter()
        baseline_computation_times.append(end_time_base - start_time_base)
        print(f"Iteration {i} Finished")

    print(efficiency_computation_times)
    print(f"Mean efficiency computation time: {sum(efficiency_computation_times) / len(efficiency_computation_times)}")

    print(baseline_computation_times)
    print(baseline_moves_two)
    print(f"Mean baseline computation time: {sum(baseline_computation_times) / len(baseline_computation_times)}")


