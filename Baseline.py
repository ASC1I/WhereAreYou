import Ship
import Astar
import random

# move to other script later
def apply_instructions(ship: Ship, bot_locations: list, instruction_set: list) -> list:
    updated_bot_locations = set()
    for loc in bot_locations:
        new_pos = loc
        for instruction in instruction_set:
            x = new_pos[0] + instruction[0]
            y = new_pos[1] + instruction[1]
            if x < 0 or x >= ship.size or y < 0 or y >= ship.size or ship.map[x, y] != 1:
                continue
            else:
                new_pos = tuple(map(sum, zip(new_pos, instruction)))
        updated_bot_locations.add(new_pos)
    return list(updated_bot_locations)


def baseline_strategy(ship: Ship) -> list:
    number_of_moves = 0
    complete_instructions = []
    bot_locations = ship.open_cells
    target_cell = random.choice(ship.dead_ends)
    while(len(bot_locations) > 1):
        start_cell = random.choice(bot_locations)
        if start_cell == target_cell:
            continue
        instruction_set = Astar.construct_instruction_set(ship.map, start_cell, target_cell)
        number_of_moves += len(instruction_set)
        complete_instructions.append(instruction_set)
        #for debugging
        sorted_loc = sorted(bot_locations, key=lambda item: (item[0], item[1]))
        print("loc", sorted_loc)
        print("instruction",instruction_set)
        #replace sorted with bot_location eventually
        bot_locations = apply_instructions(ship, sorted_loc, instruction_set)
    print("# of moves taken:", number_of_moves)


    return complete_instructions

