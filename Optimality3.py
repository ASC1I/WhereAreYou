from queue import PriorityQueue
import random
from treelib import Tree, Node
from Ship import Ship
import Astar
import Baseline
import numpy as np

#random.seed(21)

counter = 0
def increment_counter():
    global counter
    counter += 1

class Data:
    def __init__(self, locations: list, direction: tuple):
        self.locations = locations
        self.direction = direction

def generate_lookup_table(ship: Ship, target_cell: tuple) -> dict:
    lookup_table = {}
    for location in ship.open_cells:
        if location == target_cell:
            lookup_table[location] = []
            continue
        instruction = Astar.construct_instruction_set(ship.map, location, target_cell)
        lookup_table[location] = instruction
    return lookup_table

def find_farthest_cell(lookup_table: dict, locations: list) -> tuple:
    farthest_cell = None
    max_distance = -1
    for location in locations:
        if location in lookup_table:
            distance = len(lookup_table[location])
            if distance > max_distance:
                max_distance = distance
                farthest_cell = location
    return farthest_cell

def gen_children(tree: Tree, parent: Node, ship: Ship, locations: list) -> list:
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # left, right, up, down
    children = []  # List of Node
    for direction in directions:
        if parent.data.direction and tuple(map(sum, zip(direction, parent.data.direction))) == (0, 0):
            continue
        new_locations = ship.apply_instructions(locations,[direction])  # Comeback and Prune new_locations with existing locations
        # print("direction:", direction)
        if len(new_locations) >= 1:
            node = tree.create_node(
                identifier=counter,
                data=Data(new_locations, direction),
                parent=parent.identifier
            )
            increment_counter()
            children.append(node)
    return children

def a_star_optimality(ship: Ship, tree: Tree) -> int:
    target_cell = random.choice(ship.dead_ends)
    print(f"Target cell: {target_cell}")
    lookup_table = generate_lookup_table(ship, target_cell)
    fringe = PriorityQueue()  # tuple[depth(TreeNode) + find_farthest_cell(TreeNode.data.locations), TreeNode]

    root = tree.create_node(
        identifier=counter,
        data=Data(ship.open_cells, None)
    )
    cost = 0 + len(lookup_table[find_farthest_cell(lookup_table, ship.open_cells)])
    fringe.put((cost, root))
    increment_counter()

    while fringe.qsize() > 0:
        priority, curr_node = fringe.get()
        # print(f"id: {curr_node.identifier}")
        # print(f"priority: {priority}")
        if len(curr_node.data.locations) == 1:
            print("Solution found!")
            return curr_node.identifier
        depth = tree.level(curr_node.identifier)
        children = gen_children(tree, curr_node, ship, curr_node.data.locations)
        for child in children:
            # print(child.identifier, child.data.locations)
            farthest_cell = find_farthest_cell(lookup_table, child.data.locations)
            if farthest_cell == target_cell:
                print("Solution found!")
                return child.identifier
            cost = depth + 1 + len(lookup_table[farthest_cell])
            # print(f"cost: {cost}")
            fringe.put((cost, child))

def display_steps(ship:Ship, solution:list) -> None:
    display = np.full((ship.size, ship.size), " ")
    for i in range(ship.size):
        for j in range(ship.size):
            if ship.map[i,j] == 1:
                display[i, j] = "0"
            else:
                display[i, j] = "#"
    print(display)
    curr_bot_location = ship.open_cells
    for dir in solution:
        if dir == (0, -1):
            print("move LEFT")
        elif dir == (0, 1):
            print("move RIGHT")
        elif dir == (1, 0):
            print("move DOWN")
        else:
            print("move UP")
        for loc in curr_bot_location:
            display[loc[0]][loc[1]] = " "
        curr_bot_location = ship.apply_instructions(curr_bot_location, [dir])
        for loc in curr_bot_location:
            display[loc[0]][loc[1]] = "0"
        print(display)

if __name__ == "__main__":
    ship = Ship(4)
    print("Ship map:")
    print(ship.map)
    tree = Tree()
    target_id = a_star_optimality(ship, tree)
    target_node = tree.get_node(target_id)
    baseline_solution, baseline_moves = Baseline.baseline_strategy(ship)
    if target_node is None:
        print(f"Node {target_id} not found in tree")
    else:
        instrs = []
        cur = target_node
        while cur is not None and cur.identifier != tree.root:
            if getattr(cur, 'data', None) is not None and cur.data.direction is not None:
                instrs.append(cur.data.direction)
            cur = tree.parent(cur.identifier)
        instrs = instrs[::-1]
        print(f"Instructions to reach node {target_id}: {instrs}")
        print(f"baseline moves: {baseline_moves}")
    # tree.show()

    display_steps(ship, instrs)
