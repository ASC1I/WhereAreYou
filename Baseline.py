from Ship import Ship
import random
from Reusables import construct_instruction_set

def baseline_strategy(ship: Ship, init_bot_locations: list, target_cell: tuple) -> list:
    number_of_moves = 0
    complete_instructions = []
    bot_locations = init_bot_locations

    while(len(bot_locations) > 1):
        start_cell = random.choice(bot_locations)
        if start_cell == target_cell:
            continue
        instruction_set = construct_instruction_set(ship.map, start_cell, target_cell, "astar")
        bot_locations = ship.apply_instructions(bot_locations, instruction_set)
        number_of_moves += len(instruction_set)
        complete_instructions.append(instruction_set)
    return complete_instructions, number_of_moves, bot_locations