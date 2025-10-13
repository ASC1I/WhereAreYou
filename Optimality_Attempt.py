import queue
import random
from treelib import Tree
from Ship import Ship
from Reusables import construct_instruction_set

class Data:
    def __init__(self, locations, instructions):
        self.locations = locations
        self.instructions = instructions

def generate_lookup_table(ship:Ship, target_cell:tuple) -> dict:
    lookup_table = {}
    for location in ship.open_cells:
        if location == target_cell:
            continue
        lookup_table[location] = construct_instruction_set(ship.map, location, target_cell, "astar")
    return lookup_table


def bfs(ship: Ship, tree: Tree) -> None:
    target_cell = random.choice(ship.dead_ends)
    print('target_cell', target_cell)
    lookup_table = generate_lookup_table(ship, target_cell)
    root_node_id = tree.root
    fringe = queue.Queue()
    fringe.put(root_node_id)

    counter = 1

    while fringe.qsize() > 0:
        parent_id = fringe.get()
        parent_node = tree.get_node(parent_id)
        if parent_node is None:
            continue
        bot_locations = parent_node.data.locations

        for i, location in enumerate(bot_locations):
            if location == target_cell:
                continue
            instruction_set = lookup_table[location]
            curr_bot_locations = ship.apply_instructions(bot_locations, instruction_set)
            if len(curr_bot_locations) >= 1:
                new_node_id = f"node{counter}"
                counter += 1
                tree.create_node(
                    tag=f"State {new_node_id}",
                    identifier=new_node_id,
                    parent=parent_id,
                    data=Data(curr_bot_locations, instruction_set)
                )
                fringe.put(new_node_id)

def visualize_tree(tree: Tree) -> None:
    root = tree.get_node(tree.root)
    print(f"Root: {root.tag}")
    print(f"  Bot positions: {root.data.locations}")

    def print_subtree(node, level = 0):
        children = tree.children(node.identifier)
        for child in children:
            indent = "  " * (level + 1)
            print(f"{indent}└── {child.tag}")
            print(f"{indent}    Bot positions: {child.data.locations}")
            if child.data.instructions:
                print(f"{indent}    Instructions: {child.data.instructions}")
            print_subtree(child, level + 1)

    print_subtree(root)

def show_valid_solutions(tree: Tree) -> list:
    solutions = []
    root = tree.get_node(tree.root)
    def print_path(node, current_path):
        children = tree.children(node.identifier)
        # print path if at leaf node
        if not children:
            # print(f"Solution: # of moves {sum(len(sublist) for sublist in current_path)}"
            #       f" depth: {len(current_path)}")
            solutions.append((sum(len(sublist) for sublist in current_path),len(current_path)))
            return
        # recurse if not a leaf node
        for child in children:
            new_path = current_path[:]
            if child.data.instructions:
                new_path.append(child.data.instructions)
            print_path(child, new_path)
    print_path(root, [])
    return solutions

if __name__ == "__main__":
    ship = Ship(5)
    print("Ship map:")
    print(ship.map)
    tree = Tree()
    tree.create_node(
        tag="Initial State",
        identifier="root_0",
        data=Data(ship.open_cells, None)
    )

    bfs(ship, tree)
    solution = show_valid_solutions(tree)

    # --- Smallest First Number ---
    min_first_value = min(solution, key=lambda x: x[0])[0]
    smallest_first_num_tuples = [t for t in solution if t[0] == min_first_value]

    # --- Smallest Second Number ---
    min_second_value = min(solution, key=lambda x: x[1])[1]
    smallest_second_num_tuples = [t for t in solution if t[1] == min_second_value]

    print(f"Solutions with the lowest number of moves ({min_first_value}): {smallest_first_num_tuples}")
    print(f"Solutions with the lowest depth ({min_second_value}): {smallest_second_num_tuples}")