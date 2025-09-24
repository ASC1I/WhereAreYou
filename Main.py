from Ship import Ship
import Baseline


if __name__ == "__main__":
    ship = Ship(3)
    solution = Baseline.baseline_strategy(ship)
    print(solution)
    print(len(solution))