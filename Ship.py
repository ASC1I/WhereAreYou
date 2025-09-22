import numpy as np
import random


class Ship:
    def __init__(self, size: int) -> None:
        self.size = size
        self.map = None
        self.opened_cells = set()
        self.generate()

    def generate(self) -> None:
        # 0 represent closed cells
        self.map = np.zeros((self.size, self.size), dtype=int)

        start_row, start_col = random.randint(0, self.size - 1), random.randint(0, self.size - 1)
        self.open_cell(start_row, start_col)

        while True:
            closed = self.find_all_closed()
            if len(closed) == 0:
                break

            row, col = random.choice(closed)
            self.open_cell(row, col)

        dead_ends = self.find_dead_ends()
        chosen_dead_ends = random.sample(dead_ends, len(dead_ends) // 2)

        for row, col in chosen_dead_ends:
            closed_neighbors = self.find_closed_neighbors(row, col)
            if len(closed_neighbors) != 0:
                x, y = random.choice(closed_neighbors)
                self.open_cell(x, y)

    def open_cell(self, row: int, col: int) -> None:
        self.map[row, col] = 1
        print(self.map)
        print()
        self.opened_cells.add((row, col))

    # find all closed cells with exactly 1 open neighbor
    def find_all_closed(self) -> list:
        blocked = []
        for row in range(self.size):
            for col in range(self.size):
                if self.map[row, col] == 0:
                    open_cnt = self.open_neighbor_count(row, col)
                    if open_cnt == 1:
                        blocked.append((row, col))

        return blocked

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

    def find_dead_ends(self) -> list:
        dead_ends = []

        for row, col in self.opened_cells:
            open_cnt = self.open_neighbor_count(row, col)
            if open_cnt == 1:
                dead_ends.append((row, col))

        return dead_ends

    # We open a random closed neighbors of half of the dead_ends
    def find_closed_neighbors(self, row: int, col: int) -> list:
        closed_neighbors = []
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right

        for dx, dy in directions:
            x, y = row + dx, col + dy
            if x < 0 or x >= self.size or y < 0 or y >= self.size or self.map[x, y] != 0:
                continue
            else:
                closed_neighbors.append((x, y))

        return closed_neighbors


if __name__ == "__main__":
    ship = Ship(3)
    print("final")
    print(ship.map)
    print(ship.find_dead_ends())

# if __name__ == "__main__":
#     dends = []
#     for i in range(1000):
#         ship = Ship(8)
#         dends.append(len(ship.find_dead_ends()))
#     print(dends)