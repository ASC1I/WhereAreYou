import Ship
import Astar
import random

# move to other script later
def apply_instructions(ship: Ship, bot_locations: list, instruction_set: list) -> list:
    updated_bot_locations = set()
    for loc in bot_locations:
        for instruction in instruction_set:
            new_pos = tuple(map(sum, zip(loc, instruction)))
            x = new_pos[0]
            y = new_pos[1]
            if x < 0 or x >= ship.size or y < 0 or y >= ship.size or ship.map[x, y] != 1:
                updated_bot_locations.add(loc)
                continue
            updated_bot_locations.add(new_pos)
    return list(updated_bot_locations)


def baseline_strategy(ship: Ship) -> list:
    complete_instructions = []
    bot_locations = ship.open_cells
    targetCell = random.choice(ship.dead_ends)

    while(len(bot_locations) > 1):
        startCell = random.choice(bot_locations)
        results = Astar.a_star_search(ship.map, startCell, targetCell)
        shortest_path = Astar.find_shortest_path(results[2], startCell, targetCell)
        instruction_set = Astar.construct_instruction_set(shortest_path)

        complete_instructions.append(instruction_set)
        bot_locations = apply_instructions(ship, bot_locations, instruction_set)

    return complete_instructions

