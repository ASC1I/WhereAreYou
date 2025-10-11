from Ship import Ship
from Baseline import baseline_strategy
from Efficiency import stochastic_hill_climbing_gbfs, get_shortest_distance_lookup_table
import random
import numpy as np
import time 

ALPHA = 0.01
BETA = 0.1
DIRECTIONS = [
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

if __name__ == "__main__":

    start_time = time.perf_counter()
    ship = Ship(100)
    end_time = time.perf_counter()
    target_cell = random.choice(ship.dead_ends)
    init_bot_locations = ship.open_cells

    print(f"{ship.size}x{ship.size} Ship has been generated! generation time: {end_time - start_time}")

    start_time = time.perf_counter()
    sdt_lookup_table = get_shortest_distance_lookup_table(ship, target_cell)
    end_time = time.perf_counter()

    print(f"Shortest distance to {target_cell} lookup table has been generated! Generation time: {end_time - start_time}")

    start_time = time.perf_counter()
    efficency_solution, obj_function_results, b = stochastic_hill_climbing_gbfs(ship, sdt_lookup_table, target_cell, DIRECTIONS, ALPHA, BETA)
    end_time = time.perf_counter()

    print(f"Efficiency computation time: {end_time - start_time}")

    start_time = time.perf_counter()
    baseline_solution, baseline_moves_two, baseline_locations = baseline_strategy(ship, init_bot_locations, target_cell)
    end_time = time.perf_counter()

    print(f"Baseline computation time: {end_time - start_time}")




