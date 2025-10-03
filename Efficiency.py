from Ship import Ship
import random
from Astar import manhattan_dist

MAX_ITERATIONS = 10000

random.seed(50)

ship = Ship(60)
print(ship.map)
directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
target_cell = random.choice(ship.dead_ends)
init_bot_locations = ship.open_cells


def obj_function(bot_locations, target_cell):
  man_distance_sum = 0
  for bot_location in bot_locations: 
    man_distance_sum += manhattan_dist(bot_location, target_cell)
  return man_distance_sum

def get_neighbor_bl_states(curr_bl_state):
  neighbor_bl_states = []
  neighbor_bl_state = []
  directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

  for direction in directions:
    neighbor_bl_state = ship.apply_instructions(curr_bl_state, [direction])
    neighbor_bl_states.append(neighbor_bl_state)
  
  return neighbor_bl_states

def simulated_annealing(init_bl_state, target_cell) :
  x = init_bl_state
  print(obj_function(x, target_cell))
  prev = dict()
  for i in range(MAX_ITERATIONS):
      x_prime = random.choice(get_neighbor_bl_states(x))
      print(obj_function(x, target_cell))
      if (obj_function(x_prime, target_cell) < obj_function(x, target_cell)):
        x = x_prime
        #prev[x] = x_prime

simulated_annealing(ship.open_cells, target_cell)