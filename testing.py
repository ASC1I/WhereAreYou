import queue
import random
from treelib import Tree
from Ship import Ship
import Astar
Ss
random.seed(49)

class Data:
    def __init__(self, locations, instructions):
        self.locations = locations
        self.instructions = instructions


def BFS(ship: Ship, tree: Tree) -> None:
    target_cell = random.choice(ship.dead_ends)
    print('target_cell', target_cell)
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

            instruction_set = Astar.construct_instruction_set(ship.map, location, target_cell)
            curr_bot_locations = ship.apply_instructions(bot_locations, instruction_set)

            if len(curr_bot_locations) > 1:
                new_node_id = f"node{counter}"
                counter += 1

                tree.create_node(
                    tag=f"State {new_node_id}",
                    identifier=new_node_id,
                    parent=parent_id,
                    data=Data(curr_bot_locations, instruction_set)
                )
                fringe.put(new_node_id)


def simple_tree_visualization(tree: Tree) -> None:
    root = tree.get_node(tree.root)
    print(f"Root: {root.tag}")
    print(f"  Bot positions: {root.data.locations}")
    if root.data.instructions:
        print(f"  Instructions: {root.data.instructions}")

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

    BFS(ship, tree)
    simple_tree_visualization(tree)