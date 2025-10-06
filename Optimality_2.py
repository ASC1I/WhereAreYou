from queue import PriorityQueue
import random
from treelib import Tree
from Ship import Ship
import Astar

class Data:
    def __init__(self, locations, instructions):
        self.locations = locations
        self.instructions = instructions

def generate_lookup_table(ship:Ship, target_cell:tuple) -> dict:
    lookup_table = {}
    for location in ship.open_cells:
        if location == target_cell:
            continue
        instruction = Astar.construct_instruction_set(ship.map, location, target_cell)
        lookup_table[location] = (len(instruction), instruction[0])
    return lookup_table


def a_star_optimality(ship: Ship, tree: Tree) -> None:
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
    target_cell = random.choice(ship.dead_ends)
    print('target_cell', target_cell)
    root_node_id = tree.root
    fringe = PriorityQueue()
    fringe.put(root_node_id)

    counter = 1

    while fringe.qsize() > 0:
        parent_id = fringe.get()
        parent_node = tree.get_node(parent_id)
        if parent_node is None:
            continue
        location = parent_node.data.locations[0]
        bot_locations = parent_node.data.locations
        for dir in directions:
            if parent_node.data.instructions and tuple(map(sum, zip(dir, parent_node.data.instructions[0]))) == (0,0):
                continue
            curr_bot_locations = ship.apply_instructions(bot_locations, [dir])
            if len(curr_bot_locations) > 1:
                new_node_id = f"node{counter}"
                counter += 1
                tree.create_node(
                    tag=f"State {new_node_id}",
                    identifier=new_node_id,
                    parent=parent_id,
                    data=Data(curr_bot_locations, [dir])
                )
                fringe.put(new_node_id)

if __name__ == "__main__":
    ship = Ship(3)
    print("Ship map:")
    print(ship.map)
    tree = Tree()
    tree.create_node(
        tag="Initial State",
        identifier="root_0",
        data=Data(ship.open_cells, None)
    )

