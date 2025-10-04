from Ship import Ship
import random
from Astar import manhattan_dist
import numpy as np

def give_bot_map(bot_locations, ship_size, target_cell) :
  bot_map = np.full((ship_size, ship_size), " ")
  for bl in bot_locations: 
    bot_map[bl[0]][bl[1]] = "#"
  bot_map[target_cell[0]][target_cell[1]] = "@"
  return bot_map

def obj_function(bot_locations, target_cell):
  man_distance_sum = 0
  for bot_location in bot_locations: 
    man_distance_sum += manhattan_dist(bot_location, target_cell)
  return man_distance_sum

# Previously computed all neighboring states. Most likely caused unnecessary computation overhead.
def get_neighbor_bl_state(curr_bl_state, ship, direction_index):
  neighbor_bl_state = []
  directions = [[(0, -1)], [(0, 1)], [(-1, 0)], [(1, 0)], [(0, 1), (1, 0)], [(1, 0), (0, -1)], [(0, -1), (-1, 0)], [(-1, 0), (0, 1)], 
                [(0, -1), (0, -1)], [(0, 1), (0, 1)], [(1, 0), (1, 0)], [(-1, 0), (-1, 0)], [(0, 1), (0, -1)], [(0, -1), (0, 1)], [(-1, 0), (1, 0)], [(1, 0), (-1, 0)]]

  neighbor_bl_state = ship.apply_instructions(curr_bl_state, directions[direction_index])
  
  return neighbor_bl_state

# our standard probability formula for simulated annealing.
def probability(delta, temp):
  if (delta > 0):
    return 1
  else :
    # here our delta is guaranteed to be negative which will give us a value between 0 to 1.
    if (temp == 0):
      temp = 1e-50
    return np.exp(delta / temp)

# a function we can use to decrease temp linearly. 
def decrease_temp_lin(temp, alpha):
  return temp - alpha

# a function we can use to decrease temp exponentially. 
def decrease_temp_exp(temp, alpha):
  return temp * alpha

# a function we can use to decrease temp logarithmically. 
def decrease_temp_log(init_temp, current_iteration):
  return (init_temp / np.log(current_iteration + 1))

def simulated_annealing(ship, target_cell, cooling_choice, max_iterations, temp, temp_alpha) :
  x = ship.open_cells
  directions = [[(0, -1)], [(0, 1)], [(-1, 0)], [(1, 0)], [(0, 1), (1, 0)], [(1, 0), (0, -1)], [(0, -1), (-1, 0)], [(-1, 0), (0, 1)], 
                [(0, -1), (0, -1)], [(0, 1), (0, 1)], [(1, 0), (1, 0)], [(-1, 0), (-1, 0)], [(0, 1), (0, -1)], [(0, -1), (0, 1)], [(-1, 0), (1, 0)], [(1, 0), (-1, 0)]]
  instruction_list = []
  obj_function_results = []
  init_temp = temp
  
  for i in range(max_iterations):
      
      rand_direction_index = random.randint(0, len(directions) - 1)
      x_prime = get_neighbor_bl_state(x, ship, rand_direction_index)
      x_obj_result = obj_function(x, target_cell)
      x_prime_obj_result = obj_function(x_prime, target_cell) 
      obj_function_results.append(x_obj_result)
      p = probability(x_prime_obj_result - x_obj_result, temp)

      if (i == 0):
        print(p)

      #print(obj_function_results[len(obj_function_results) - 1])

      # if x_obj_result == x_prime_obj_result:
      #   break
      if x_obj_result == 0: 
        break
      elif (temp < 1e-10):
        print("Temperature too low! Stopped at iteration: ", i)
        break

      # different options for temp, exponential seems to work the best for this. Logarithmic is the worst. 
      match cooling_choice: 
        case 1:
          temp = decrease_temp_lin(temp, temp_alpha)
        case 2:
          temp = decrease_temp_exp(temp, temp_alpha)
        case 3:
          temp = decrease_temp_log(init_temp, i)
      
      if x_prime_obj_result <= x_obj_result:
        x = x_prime
        instruction_list.append(directions[rand_direction_index])
      # elif p > np.random.rand() :
      #   x = x_prime
      #   instruction_list.append(directions[rand_direction_index])

      # x = x_prime
      # instruction_list.append(rand_direction)

  return instruction_list, obj_function_results, x

# ------- REMOVE OR COMMENT, FOR TESTING PURPOSES -------
# random.seed(50)
# ship = Ship(50)

# MAX_ITERATIONS = 100000
# TEMP = 1000000
# TEMP_ALPHA = 0.994

# target_cell = random.choice(ship.dead_ends)
# init_bot_locations = ship.open_cells

# print(ship.map)
# print(f"Target Cell Example: {target_cell}")

# instruction_list, obj_function_results, current_bot_locations = simulated_annealing(ship, target_cell, 2, MAX_ITERATIONS, TEMP, TEMP_ALPHA)
# print(f" Initial Bot Map: \n{give_bot_map(init_bot_locations, len(ship.map), target_cell)}\n")
# print(f" Minimized Bot Map: \n{give_bot_map(current_bot_locations, len(ship.map), target_cell)}\n")
# print(f"# of Moves Taken: \n{len(instruction_list)}")
# #print(f"Instruction List: \n{instruction_list}")
# print(f"Objective Function Outputs Over Time: \n{obj_function_results[len(obj_function_results) - 1]}")

# -------------------------------------------------------

# def hp_sweep(temp, temp_alpha, cooling_schedule):
#   final_obj_results = []
#   for i in range(1, 1000):
#     current_bot_locations, instruction_list, obj_function_results = simulated_annealing(ship.open_cells, target_cell, cooling_schedule, MAX_ITERATIONS, temp, temp_alpha - (i / 1000))
#     final_obj_results.append(obj_function_results[len(obj_function_results) - 1])
#   return final_obj_results

# print(hp_sweep(TEMP, TEMP_ALPHA, 2))