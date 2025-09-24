from Ship import Ship
import Baseline
import random

if __name__ == "__main__":
    ship = Ship(25)
    print(ship.map)
    solution = Baseline.baseline_strategy(ship)
    print(solution)

