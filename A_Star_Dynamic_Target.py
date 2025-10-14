from queue import PriorityQueue
import random
from treelib import Tree, Node
from Baseline import baseline_strategy
from Ship import Ship
from Reusables import construct_instruction_set
import numpy as np
import time

counter = 0
def increment_counter():
    global counter
    counter += 1

class Data:
    def __init__(self, locations: list, direction: tuple, target_cell: tuple | None = None):
        self.locations = locations
        self.direction = direction
        self.target_cell = target_cell

def generate_distance_table(ship: Ship) -> dict:
    distance_table = {}
    for location1 in ship.open_cells:
        for location2 in ship.open_cells:
            if location1 == location2:
                distance_table[(location1, location2)] = 0
                continue
            instruction = construct_instruction_set(ship.map, location1, location2, "astar")
            distance_table[(location1, location2)] = len(instruction)
    return distance_table

def gen_children(tree: Tree, parent: Node, ship: Ship, locations: list) -> list:
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # left, right, up, down
    children = []  # List of Node
    for direction in directions:
        if parent.data.direction and tuple(map(sum, zip(direction, parent.data.direction))) == (0, 0):
            continue
        new_locations = ship.apply_instructions(locations,[direction])  # Come back and Prune new_locations with existing locations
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

def find_farthest_cell(distance_table: dict, locations: list, target_cell: tuple) -> tuple:
    farthest_cell = None
    max_distance = -1
    for loc in locations:
        if (loc, target_cell) in distance_table:
            distance = distance_table[(loc, target_cell)]
            if distance > max_distance:
                max_distance = distance
                farthest_cell = loc
    return farthest_cell

def choose_target_cell(ship: Ship, locations: list, lookup: dict[tuple, int]) -> tuple:
    x_coords, y_coords = zip(*locations)
    x_min, x_max = min(x_coords), max(x_coords)
    y_min, y_max = min(y_coords), max(y_coords)
    candidates = ship.open_cells
    min_sum = sum(lookup.values())
    target_cell = None
    for cand in candidates:
        curr_sum = 0
        for location in locations:
            if x_min <= location[0] <= x_max and y_min <= location[1] <= y_max:
                curr_sum += lookup[(cand, location)]
        if curr_sum < min_sum:
            min_sum = curr_sum
            target_cell = cand
    return target_cell

def a_star_dynamic_target(ship: Ship, tree: Tree, multiplier: float) -> int:
    distance_table = generate_distance_table(ship)
    target_cell = choose_target_cell(ship, ship.open_cells, distance_table)
    # print(f"Chosen target cell: {target_cell}")
    fringe = PriorityQueue()  # tuple[depth(TreeNode) + find_farthest_cell(TreeNode.data.locations), TreeNode]

    root = tree.create_node(
        identifier=counter,
        data=Data(ship.open_cells, None, target_cell)
    )

    farthest_cell = find_farthest_cell(distance_table, ship.open_cells, target_cell)
    cost = multiplier * distance_table[(farthest_cell, target_cell)]
    fringe.put((cost, root))
    increment_counter()

    firstIteration = True

    while fringe.qsize() > 0:
        priority, curr_node = fringe.get()
        if firstIteration:
            print(f"Chosen target cell: {target_cell}")
            firstIteration = False
        else:
            target_cell = choose_target_cell(ship, curr_node.data.locations, distance_table)
            curr_node.data.target_cell = target_cell
        # print(f"id: {curr_node.identifier}")
        # print(f"priority: {priority}")
        if len(curr_node.data.locations) == 1:
            print("Solution found!")
            return curr_node.identifier
        depth = tree.level(curr_node.identifier)
        children = gen_children(tree, curr_node, ship, curr_node.data.locations)
        for child in children:
            # print(child.identifier, child.data.locations)
            farthest_cell = find_farthest_cell(distance_table, child.data.locations, target_cell)
            if farthest_cell == target_cell:
                print("Solution found!")
                return child.identifier
            cost = depth + 1 + multiplier * distance_table[(farthest_cell, target_cell)]
            # print(f"cost: {cost}")
            fringe.put((cost, child))

def retrieve_solution(target_node, tree: Tree):
    targets = []
    instr = []
    if target_node is None:
        print(f"Node {target_id} not found in tree")
    else:
        instr = []
        targets = []
        cur = target_node
        while cur is not None and cur.identifier != tree.root:
            if getattr(cur, 'data', None) is not None and cur.data.direction is not None:
                instr.append(cur.data.direction)
            if getattr(cur, 'data', None) is not None and cur.data.target_cell is not None:
                targets.append(cur.data.target_cell)
            cur = tree.parent(cur.identifier)

        instr = instr[::-1]
        targets.append(tree.get_node(0).data.target_cell)  # Append the final target cell
        targets = targets[::-1]
        print(f"Target cells along the path: {targets}")
        print(f"Instructions to reach node {target_id}: {instr}")
        print(f"Number of total moves: {len(instr)}")
    return instr, targets

def display_steps(ship: Ship, solution: list, targets: list) -> None:
    display = np.full((ship.size, ship.size), " ")
    for i in range(ship.size):
        for j in range(ship.size):
            if ship.map[i, j] == 1:
                display[i, j] = "0"
            else:
                display[i, j] = "#"
    print(f"Target cell: {targets.pop(0)}")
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
        if targets:
            print(f"Target cell: {targets.pop(0)}")
        print(display)

def discover_min_bots(ship: Ship) -> list:
    current_bot_locations = ship.open_cells
    iterations = 1000
    for i in range(iterations):
        cell = random.choice(current_bot_locations)
        current_bot_locations.remove(cell)
        target_id = a_star_dynamic_target(ship, tree, 2)
    instr, targets = retrieve_solution(tree.get_node(target_id), tree)
    counter = 0



random.seed(11)
if __name__ == "__main__":
    ship = Ship(3)
    print("Ship map:")
    print(ship.map)

    # start_time = time.perf_counter()
    # a,b,c = baseline_strategy(ship, ship.open_cells, random.choice(ship.dead_ends))
    # end_time = time.perf_counter()
    # print()
    # print(f"Number of total moves: {b}")
    # print(f"Time: {round(end_time - start_time,5)}")

    tree = Tree()
    start_time = time.perf_counter()
    target_id = a_star_dynamic_target(ship, tree, 1)
    end_time = time.perf_counter()
    print()
    instr, targets = retrieve_solution(tree.get_node(target_id), tree)
    print(f"Time: {round(end_time - start_time,5)}")
    display_steps(ship, instr, targets)
    # tree2 = Tree()
    # counter = 0
    # start_time = time.perf_counter()
    # target_id = a_star_dynamic_target(ship, tree2, 2)
    # end_time = time.perf_counter()
    # print()
    # instr, targets = retrieve_solution(tree2.get_node(target_id), tree2)
    # print(f"Time: {round(end_time - start_time,5)}")
