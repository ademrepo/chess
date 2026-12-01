# Runs objective 2 (backtracking + MRV heuristic) in the terminal and prints the tour.
#   python csp/main_heuristics.py

import sys
import time

from heuristics import backtracking_heuristic
from knight_csp import Knight
from main_backtracking import print_tour

sys.setrecursionlimit(10000)


if __name__ == "__main__":
    knight = Knight()
    start = time.perf_counter()
    result = backtracking_heuristic(knight)
    elapsed = time.perf_counter() - start
    if result is None:
        print("No tour found.")
    else:
        backtracks = result.nodes - (len(result.assignment) - 1)
        print(f"Tour found in {elapsed * 1000:.2f} ms ({len(result.assignment)} squares, "
              f"{result.nodes} moves tried, {backtracks} backtracks):")
        print_tour(result)
