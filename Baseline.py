import Ship
import Astar
import random

def baseline_strategy(ship: Ship) -> list:
    number_of_moves = 0
    complete_instructions = []
    #bot_locations = ship.open_cells
    target_cell = random.choice(ship.dead_ends)
    while(len(ship.bot_locations) > 1):
        start_cell = random.choice(ship.bot_locations)
        if start_cell == target_cell:
            continue
        instruction_set = Astar.construct_instruction_set(ship.map, start_cell, target_cell)
        number_of_moves += len(instruction_set)
        complete_instructions.append(instruction_set)
        ship.apply_instructions(instruction_set)
    print("# of moves taken:", number_of_moves)

    return complete_instructions

