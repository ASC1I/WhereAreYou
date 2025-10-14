from Efficiency import stochastic_hill_climbing_gbfs, get_shortest_distance_lookup_table
import time 
from Ship import Ship
import random
import numpy as np


# Helper function that helped visualize the starting bot locations. 
def give_bot_map(ship: Ship, starting_bot_locations: list, target_cell: tuple):
    bot_map = np.full((ship.size, ship.size), " ")
    
    for x in range(ship.size):
        for y in range(ship.size):
            if (x, y) in starting_bot_locations and (x, y) != target_cell:
                bot_map[x][y] = "0"
            elif (x, y) == target_cell: 
                bot_map[x][y] = "$"
    return bot_map

# Objective function that obtains the computational time using Stochastic Hill Climbing GBFS with a subset of starting bot locations. 
def obj_function(ship: Ship, starting_bot_locations: list, sdt_lookup_table: dict, target_cell: tuple, directions: list, alpha: int, beta: int): 
    start_time = time.perf_counter() 
    stochastic_hill_climbing_gbfs(ship, starting_bot_locations, sdt_lookup_table, target_cell, directions, alpha, beta)
    end_time = time.perf_counter()
    return end_time - start_time

# This code gets the smallest subset of bot locations with the most amount of time spent computing using Stochastic Hill Climbing GBFS Efficiency Strategy.
def get_smallest_bot_subset_using_SHCGBFS(ship: Ship, starting_bot_locations: list, sdt_lookup_table: dict, target_cell: tuple, directions: list, alpha: int, beta: int): 
    sl = starting_bot_locations.copy()
    sl_prime = starting_bot_locations.copy()
    all_sl_used = False
    sl_init = starting_bot_locations.copy()
    sl_init_obj_result = None

    sl_obj_result = obj_function(ship, sl, sdt_lookup_table, target_cell, directions, alpha, beta)
    while all_sl_used == False:
        sl_indices = list(range(len(sl)))
        random.shuffle(sl_indices)
        if sl_init_obj_result == None: 
            sl_init_obj_result = sl_obj_result
        for sl_index in sl_indices: 
            sl_prime.remove(sl[sl_index])
            sl_prime_obj_result = obj_function(ship, sl_prime, sdt_lookup_table, target_cell, directions, alpha, beta)
            if sl_prime_obj_result > sl_obj_result: 
                sl = sl_prime.copy()
                sl_obj_result = sl_prime_obj_result
                break
            else: 
                sl_prime.append(sl[sl_index])
            if sl_index == sl_indices[len(sl_indices) - 1]:
                all_sl_used = True
                break

    return sl_init, sl_init_obj_result, sl, sl_obj_result

# ------- REMOVE OR COMMENT, FOR TESTING PURPOSES -------
# DIRECTIONS = [
#     [(0, -1)],
#     [(0, 1)],
#     [(-1, 0)],
#     [(1, 0)],
#     [(0, 1), (0, -1)],
#     [(0, 1), (-1, 0)],
#     [(0, 1), (1, 0)],
#     [(0, -1), (0, 1)],
#     [(0, -1), (0, -1)],
#     [(0, -1), (-1, 0)],
#     [(0, -1), (1, 0)],
#     [(-1, 0), (0, 1)],
#     [(-1, 0), (0, -1)],
#     [(-1, 0), (-1, 0)],
#     [(-1, 0), (1, 0)],
#     [(1, 0), (0, 1)],
#     [(1, 0), (0, -1)],
#     [(1, 0), (-1, 0)],
#     [(1, 0), (1, 0)]]

# ALPHA = 0.01
# BETA = 0.1

# ship = Ship(20)
# starting_bot_locations = ship.open_cells
# target_cell = random.choice(ship.open_cells)
# print(ship.map)
# print(target_cell)
# sdt_lookup_table = get_shortest_distance_lookup_table(ship, starting_bot_locations, target_cell)


# sl_init, sl_init_obj_result, sl_final, sl_final_obj_result = get_smallest_bot_subset_using_SHCGBFS(ship, starting_bot_locations, sdt_lookup_table, target_cell, DIRECTIONS, ALPHA, BETA)

# print(f"Initial # of Starting Locations: {len(sl_init)}")
# print(f"Initial Computing Time: {sl_init_obj_result}")
# print(f"Final # of Starting Locations: {len(sl_final)}")
# print(f"Final Computing Time: {sl_final_obj_result}")
# -------------------------------------------------------
