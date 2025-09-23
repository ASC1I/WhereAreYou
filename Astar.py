from queue import PriorityQueue
from Ship import Ship
import random

#random.seed(42) # REMOVE LATER, for testing purposes

ship = Ship(5)
print(ship.map)

targetCell = random.choice(ship.dead_ends)
startCell = random.choice(ship.open_cells)

print(f"Start Cell Example: {startCell}")
print(f"Target Cell Example: {targetCell}")

# Manhattan distance heuristic for A* using a starting cell coordinate and target cell coordinate
def manhattan_dist(S_coords, G_coords) -> int:
  S_coord_x = S_coords[0]
  S_coord_y = S_coords[1]
  G_coord_x = G_coords[0]
  G_coord_y = G_coords[1]
  return abs(S_coord_x - G_coord_x) + abs(S_coord_y - G_coord_y)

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

def a_star_grid_path(grid, S_coords, G_coords) :
  fringe = PriorityQueue()
  fringe.put((manhattan_dist(S_coords, G_coords), S_coords))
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
        fringe.put((cost_to_neighbor + manhattan_dist(neighbor_coords, G_coords), neighbor_coords))
  return "Fail!", dist_from_S

# return an array of direction convention such as [(0, -1), (0, 1), (-1, 0), (1, 0), ...]



print(a_star_grid_path(ship.map, startCell, targetCell))