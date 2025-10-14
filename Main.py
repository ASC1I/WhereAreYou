from Ship import Ship
from Baseline import baseline_strategy
from Efficiency import stochastic_hill_climbing_gbfs, get_shortest_distance_lookup_table
from Efficiency_Subsets import get_smallest_bot_subset_using_SHCGBFS
from A_Star_Dynamic_Target import a_star_dynamic_target, retrieve_solution, reset_counter
from treelib import Tree, Node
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
    ship = Ship(25)
    end_time = time.perf_counter()
    target_cell = random.choice(ship.dead_ends)
    starting_bot_locations = ship.open_cells

    print(f"{ship.size}x{ship.size} Ship has been generated! generation time: {end_time - start_time}")

    start_time = time.perf_counter()
    sdt_lookup_table = get_shortest_distance_lookup_table(ship, starting_bot_locations, target_cell)
    end_time = time.perf_counter()

    print(f"Shortest distance to {target_cell} lookup table has been generated! Generation time: {end_time - start_time}")
    print("-----------------------------------------------------")

    start_time = time.perf_counter()
    efficency_solution, obj_function_results, b = stochastic_hill_climbing_gbfs(ship, starting_bot_locations, sdt_lookup_table, target_cell, DIRECTIONS, ALPHA, BETA)
    end_time = time.perf_counter()

    print(f"Efficiency computation time: {end_time - start_time}")
    print("-----------------------------------------------------")

    start_time = time.perf_counter()
    baseline_solution, baseline_moves_two, baseline_locations = baseline_strategy(ship, starting_bot_locations, target_cell)
    end_time = time.perf_counter()

    print(f"Baseline computation time: {end_time - start_time}")
    print("-----------------------------------------------------")

    sl_init, sl_init_obj_result, sl_final, sl_final_obj_result = get_smallest_bot_subset_using_SHCGBFS(ship, starting_bot_locations, sdt_lookup_table, target_cell, DIRECTIONS, ALPHA, BETA)

    print(f"Efficiency Initial # of Starting Locations: {len(sl_init)}")
    print(f"Efficiency Initial Computing Time: {sl_init_obj_result}")
    print(f"Efficiency Initial # of Starting Locations: {len(sl_final)}")
    print(f"Efficiency Initial Computing Time: {sl_final_obj_result}")
    print("-----------------------------------------------------")


    small_ship = Ship(7)
    tree = Tree()
    start_time = time.perf_counter()
    target_id = a_star_dynamic_target(small_ship, tree, small_ship.open_cells,2)
    instr, targets = retrieve_solution(tree.get_node(target_id), target_id, tree)
    end_time = time.perf_counter()
    print(f"A* computation time: {end_time - start_time}")
    print("-----------------------------------------------------")


