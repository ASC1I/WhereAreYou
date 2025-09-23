from queue import PriorityQueue
from Ship import Ship
import random

ship = Ship(10)

print(ship.map)

targetCell = random.choice(list(ship.final_dead_ends))
startCell = random.choice(list(ship.opened_cells))

print(f"Start Cell Example: {startCell}")
print(f"Target Cell Example: {targetCell}")

# Manhattan distance heuristic for A* using a starting cell coordinate and target cell coordinate
def manhattan_dist(S_coords, G_coords):
  S_coord_x = S_coords[0]
  S_coord_y = S_coords[1]
  G_coord_x = G_coords[0]
  G_coord_y = G_coords[1]
  return abs(S_coord_x - G_coord_x) + abs(S_coord_y - G_coord_y)


def a_star_search(S_coords) :
  fringe = PriorityQueue()
  fringe.put((0, S_coords))
  prev = dict()
  dist_from_S = dict()
  dist_from_S[S_coords] = 0

  while fringe.qsize() > 0:
    priority, current = fringe.get()
    if current 



a_star_search(startCell)