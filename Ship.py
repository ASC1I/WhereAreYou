import numpy as np
import random

# Ship class containing attributes for the size D of a DxD ship,
# the 2D array itself, and it's opened and closed states in the cells,
# and a set of opened cells.
class Ship:
    def __init__(self, size: int) -> None:
        self.size = size
        self.map = None
        self.open_cells = []
        self.dead_ends = []
        self.dead_ends_indices = []
        self.generate()

    def generate(self) -> None:
        # 0 represents closed cells
        self.map = np.zeros((self.size, self.size), dtype=int)

        init_row, init_col = random.randint(0, self.size - 1), random.randint(0, self.size - 1)
        self.open_cell(init_row, init_col)

        # get all closed cells with exactly one neighbor and open a closed cell at random. 
        while True:
            closed = self.find_closed_with_open_neighbor()
            if len(closed) == 0:
                break
            row, col = random.choice(closed)
            self.open_cell(row, col)

        current_dead_ends = self.find_dead_ends()
        if self.size <= 10:
            chosen_dead_ends = random.sample(current_dead_ends, len(current_dead_ends) // 3)
        else:
            chosen_dead_ends = random.sample(current_dead_ends, len(current_dead_ends) // 2)

        # Of the chosen portion of dead ends, find a closed neighbor and open it.
        for row, col in chosen_dead_ends:
            closed_neighbors = self.find_all_closed_neighbors(row, col)
            if len(closed_neighbors) != 0:
                x, y = random.choice(closed_neighbors)
                self.open_cell(x, y)

        self.dead_ends = self.find_dead_ends()
        self.dead_ends_indices = list(range(len(self.dead_ends)))
        self.bot_locations = self.open_cells

    # Of the current cell, open the cell (set value to 1) and add coordinates to opened_cells set.
    def open_cell(self, row: int, col: int) -> None:
        self.map[row, col] = 1
        self.open_cells.append((row, col))

    # Find all closed cells with exactly one open neighbor.
    def find_closed_with_open_neighbor(self) -> list:
        blocked = []
        for row in range(self.size):
            for col in range(self.size):
                if self.map[row, col] == 0:
                    open_cnt = self.open_neighbor_count(row, col)
                    if open_cnt == 1:
                        blocked.append((row, col))
        return blocked

    # Of the current cell, count all of its opened neighbors.
    def open_neighbor_count(self, row: int, col: int) -> int:
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
        count = 0
        for dx, dy in directions:
            x, y = row + dx, col + dy
            if x < 0 or x >= self.size or y < 0 or y >= self.size or self.map[x, y] != 1:
                continue
            else:
                count += 1
        return count

    # Of the current set of opened cells, find all the dead end cells and return their coordinates. 
    def find_dead_ends(self) -> list:
        dead_ends = []
        for row, col in self.open_cells:
            open_cnt = self.open_neighbor_count(row, col)
            if open_cnt == 1:
                dead_ends.append((row, col))
        return dead_ends

    # Of the current cell, find all of its closed neighbors coordinates.
    def find_all_closed_neighbors(self, row: int, col: int) -> list:
        closed_neighbors = []
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
        for dx, dy in directions:
            x, y = row + dx, col + dy
            if x < 0 or x >= self.size or y < 0 or y >= self.size or self.map[x, y] != 0:
                continue
            else:
                closed_neighbors.append((x, y))
        return closed_neighbors

    # takes a list of tuples which represent directions and updates all bot locations after applying the directions
    def apply_instructions(self, bot_locations: list, instruction_set: list) -> list:
        updated_bot_locations = set()
        for loc in bot_locations:
            new_pos = loc
            for instruction in instruction_set:
                x = new_pos[0] + instruction[0]
                y = new_pos[1] + instruction[1]
                if x < 0 or x >= self.size or y < 0 or y >= self.size or self.map[x, y] != 1:
                    continue
                else:
                    # the following returns (a,b) + (c,d) = (a+c, b+d)
                    new_pos = tuple(map(sum, zip(new_pos, instruction)))
            updated_bot_locations.add(new_pos)
        return list(updated_bot_locations)

