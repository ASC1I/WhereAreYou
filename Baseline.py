import Ship
import random
from queue import PriorityQueue

def baseline_strategy(ship: Ship, init_bot_locations: list, target_cell: tuple) -> list:
    number_of_moves = 0
    complete_instructions = []
    bot_locations = init_bot_locations

    while(len(bot_locations) > 1):
        start_cell = random.choice(bot_locations)
        if start_cell == target_cell:
            continue
        instruction_set = construct_instruction_set(ship.map, start_cell, target_cell)
        bot_locations = ship.apply_instructions(bot_locations, instruction_set)
        number_of_moves += len(instruction_set)
        complete_instructions.append(instruction_set)
    return complete_instructions, number_of_moves, bot_locations

# Manhattan distance heuristic for A* using a starting cell coordinate and target cell coordinate
def manhattan_distance(S_coords, G_coords) -> int:
  S_coord_x = S_coords[0]
  S_coord_y = S_coords[1]
  G_coord_x = G_coords[0]
  G_coord_y = G_coords[1]
  return abs(S_coord_x - G_coord_x) + abs(S_coord_y - G_coord_y)

# Given a parent coordinate, find its child (neighboring) coordinates
def find_child_coords(grid, parent_coords) -> list:
  child_coords = []
  directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
  row = parent_coords[0]
  col = parent_coords[1]

  for dx, dy in directions: 
    x, y = row + dx, col + dy
    if x < 0 or x >= len(grid) or y < 0 or y >= len(grid) or grid[x, y] != 1:
      continue
    else: 
      child_coords.append((x, y))
  return child_coords 

# Perform A* search given a starting coordinate and goal coordinate to find the shortest path.
def a_star_search(grid, S_coords, G_coords) :
  fringe = PriorityQueue()
  fringe.put((manhattan_distance(S_coords, G_coords), S_coords))
  prev = dict()
  dist_from_S = dict()
  dist_from_S[S_coords] = 0

  while fringe.qsize() > 0:
    priority, curr_coords = fringe.get()
    curr_neighbor_coords = find_child_coords(grid, curr_coords)
    if curr_coords == G_coords:
      return "Success!", curr_coords, prev, dist_from_S
    for neighbor_coords in curr_neighbor_coords:
      cost_to_neighbor = dist_from_S[curr_coords] + 1
      if neighbor_coords not in dist_from_S or dist_from_S[neighbor_coords] > cost_to_neighbor:
        dist_from_S[neighbor_coords] = cost_to_neighbor
        prev[neighbor_coords] = curr_coords
        fringe.put((cost_to_neighbor + manhattan_distance(neighbor_coords, G_coords), neighbor_coords))
  return "Fail!", dist_from_S

# Using the previous explored nodes (prev) from A*, this function constructs the shortest path from the explored nodes. 
def find_shortest_path(prev, S_coords, G_coords):
  shortest_path = [G_coords]
  pointer_coords = G_coords

  # Iterate until we reach starting coordinates. Add to shortest path list if coordinate shows up as a key and value.
  while prev[pointer_coords] != S_coords:
    shortest_path.append(prev[pointer_coords])
    pointer_coords = prev[pointer_coords]

  shortest_path.append(S_coords)
  shortest_path.reverse()
  return shortest_path

# Given a coordinates from start to end cell, construct its instruction set by taking differences in sequence of coordinates.
def construct_instruction_set(grid, startCell, targetCell):
  results = a_star_search(grid, startCell, targetCell)
  shortest_path = find_shortest_path(results[2], startCell, targetCell)

  instruction_set = []
  for index in range(len(shortest_path) - 1):
    x_diff = shortest_path[index + 1][0] - shortest_path[index][0]
    y_diff = shortest_path[index + 1][1] - shortest_path[index][1]
    instruction_set.append((x_diff, y_diff))
  return instruction_set