import queue
import random
from Ship import Ship
import Astar

def BFS(ship: Ship) -> list:
    number_of_moves = 0
    complete_instructions = []
    visited = []
    target_cell = random.choice(ship.dead_ends)
    fringe = queue.Queue()

    for i in ship.bot_locations:
        fringe.put(i)

    while(fringe.qsize() > 0):
        start_cell = fringe.get()
        instruction_set = Astar.construct_instruction_set(ship.map, start_cell, target_cell)
        ship.apply_instructions(instruction_set)



if __name__ == "__main__":
    ship = Ship(3)
    print(ship.map)
    BFS(ship)
