# Compares Objective 1 (plain backtracking) vs Objective 2 (MRV heuristic).
#   python csp/benchmark_csp.py

import sys
import time

from backtracking import backtracking
from heuristics import HeuristicKnight, backtracking_heuristic
from knight_csp import Knight

sys.setrecursionlimit(10000)


def run_benchmark():
    plain = Knight()
    t0 = time.perf_counter()
    res_plain = backtracking(plain)
    dt_plain = time.perf_counter() - t0

    heur = HeuristicKnight()
    t0 = time.perf_counter()
    res_heur = backtracking_heuristic(heur)
    dt_heur = time.perf_counter() - t0

    for label, res, dt in (
        ("Plain backtracking (Objective 1)", res_plain, dt_plain),
        ("MRV heuristic (Objective 2)", res_heur, dt_heur),
    ):
        found = res is not None
        nodes = res.nodes if found else -1
        backtracks = nodes - (len(res.assignment) - 1) if found else -1
        print(f"{label}: found={found}, moves_tried={nodes}, backtracks={backtracks}, "
              f"time={dt * 1000:.2f} ms")


if __name__ == "__main__":
    run_benchmark()
