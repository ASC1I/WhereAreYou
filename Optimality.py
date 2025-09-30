import queue
import random
from Ship import Ship
import Astar

def BFS(ship: Ship) -> list:
    number_of_moves = 0
    complete_instructions = []

    #stores current state of bot locations at any given depth of tree
    bot_locations = [ship.open_cells]
    target_cell = random.choice(ship.dead_ends)
    fringe = queue.Queue()

    for i in bot_locations:
        fringe.put(i)

    while(fringe.qsize() > 0):
        start_cell = fringe.get()
        instruction_set = Astar.construct_instruction_set(ship.map, start_cell, target_cell)
        curr_bot_location = ship.apply_instructions(bot_locations, instruction_set)
        for i in curr_bot_location:
            fringe.put(i)


if __name__ == "__main__":
    ship = Ship(3)
    print(ship.map)
    BFS(ship)
