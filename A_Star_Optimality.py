from queue import PriorityQueue
import random
from treelib import Tree, Node
from Ship import Ship
import Astar
import numpy as np


counter = 0
def increment_counter():
    global counter
    counter += 1

class Data:
    def __init__(self, locations: list, direction: tuple, target_cell: tuple | None = None):
        self.locations = locations
        self.direction = direction
        self.target_cell = target_cell

def generate_lookup_table(ship: Ship, target_cell: tuple) -> dict:
    lookup_table = {}
    for location in ship.open_cells:
        if location == target_cell:
            lookup_table[location] = []
            continue
        instruction = Astar.construct_instruction_set(ship.map, location, target_cell)
        lookup_table[location] = instruction
    return lookup_table

def generate_distance_table(ship: Ship) -> dict:
    distance_table = {}
    for location1 in ship.open_cells:
        for location2 in ship.open_cells:
            if location1 == location2:
                distance_table[(location1, location2)] = 0
                continue
            instruction = Astar.construct_instruction_set(ship.map, location1, location2)
            distance_table[(location1, location2)] = len(instruction)
    return distance_table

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

def choose_target_cell2(ship: Ship, locations: list, lookup: dict[tuple, int]) -> tuple:
    candidates = ship.open_cells
    min_sum = sum(lookup.values())
    target_cell = None
    for cand in candidates:
        curr_sum = 0
        for location in locations:
            curr_sum += lookup[(cand, location)]
        if curr_sum < min_sum:
            min_sum = curr_sum
            target_cell = cand
    return target_cell


# THIS CODE TO FIND THE GEOMETRIC MEDIAN WAS COPIED
def choose_target_cell(ship: Ship, locations: list) -> tuple:
    # Candidates to choose from: prefer any open cell
    candidates = ship.open_cells

    # Convert locations to float points for Weiszfeld
    points = [(float(r), float(c)) for (r, c) in locations]

    # Initial guess: weighted centroid (here equal weights)
    x = sum(p[0] for p in points) / len(points)
    y = sum(p[1] for p in points) / len(points)

    eps = 1e-6
    max_iter = 1000
    for _ in range(max_iter):
        num_x = 0.0
        num_y = 0.0
        denom = 0.0
        coincident = False
        for px, py in points:
            dx = x - px
            dy = y - py
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 1e-12:
                # x is essentially at a data point -> that point is the median
                coincident = True
                x, y = px, py
                break
            w = 1.0 / dist
            num_x += px * w
            num_y += py * w
            denom += w

        if coincident:
            break

        new_x = num_x / denom
        new_y = num_y / denom
        move = ((new_x - x) ** 2 + (new_y - y) ** 2) ** 0.5
        x, y = new_x, new_y
        if move < eps:
            break

    # Map continuous median (x,y) to the nearest discrete candidate (Euclidean)
    best = None
    best_dist = float('inf')
    for cand in candidates:
        dx = x - cand[0]
        dy = y - cand[1]
        d = (dx * dx + dy * dy) ** 0.5
        if d < best_dist:
            best_dist = d
            best = cand

    return best


def find_farthest_cell_2(distance_table: dict, locations: list, target_cell: tuple) -> tuple:
    farthest_cell = None
    max_distance = -1
    for loc in locations:
        if (loc, target_cell) in distance_table:
            distance = distance_table[(loc, target_cell)]
            if distance > max_distance:
                max_distance = distance
                farthest_cell = loc
    return farthest_cell


def a_star_optimality_2(ship: Ship, tree: Tree) -> int:
    distance_table = generate_distance_table(ship)
    target_cell = choose_target_cell2(ship, ship.open_cells, distance_table)
    # print(f"Chosen target cell: {target_cell}")
    fringe = PriorityQueue()  # tuple[depth(TreeNode) + find_farthest_cell(TreeNode.data.locations), TreeNode]

    root = tree.create_node(
        identifier=counter,
        data=Data(ship.open_cells, None, target_cell)
    )
    farthest_cell = find_farthest_cell_2(distance_table, ship.open_cells, target_cell)
    cost = 0 + distance_table[(farthest_cell, target_cell)]
    fringe.put((cost, root))
    increment_counter()

    firstInteration = True

    while fringe.qsize() > 0:
        priority, curr_node = fringe.get()
        if firstInteration:
            print(f"Chosen target cell: {target_cell}")
            firstInteration = False
        else:
            target_cell = choose_target_cell2(ship, curr_node.data.locations, distance_table)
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
            farthest_cell = find_farthest_cell_2(distance_table, child.data.locations, target_cell)
            if farthest_cell == target_cell:
                print("Solution found!")
                return child.identifier
            cost = depth + 1 + distance_table[(farthest_cell, target_cell)]
            # print(f"cost: {cost}")
            fringe.put((cost, child))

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

random.seed(12)
if __name__ == "__main__":
    ship = Ship(6)
    print("Ship map:")
    print(ship.map)
    tree = Tree()
    target_id = a_star_optimality_2(ship, tree)
    target_node = tree.get_node(target_id)
    if target_node is None:
        print(f"Node {target_id} not found in tree")
    else:
        instrs = []
        targets = []
        cur = target_node
        while cur is not None and cur.identifier != tree.root:
            if getattr(cur, 'data', None) is not None and cur.data.direction is not None:
                instrs.append(cur.data.direction)
            if getattr(cur, 'data', None) is not None and cur.data.target_cell is not None:
                targets.append(cur.data.target_cell)
            cur = tree.parent(cur.identifier)

        instrs = instrs[::-1]
        targets.append(tree.get_node(0).data.target_cell)  # Append the final target cell
        targets = targets[::-1]
        print(f"Target cells along the path: {targets}")
        print(f"Instructions to reach node {target_id}: {instrs}")
        print(f"Number of total moves: {len(instrs)}")
    # tree.show()
    display_steps(ship, instrs, targets)
