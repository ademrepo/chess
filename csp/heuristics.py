from backtracking import backtracking
from knight_csp import Knight, legal_knight_moves


class HeuristicKnight(Knight):
    def remainingMoves(self, move):
        # Number of legal unvisited moves left after playing `move` (MRV).
        return len([n for n in legal_knight_moves(move) if n not in self.assignment])

    def possibleMoves(self):
        # Order candidate moves using MRV: fewest remaining legal moves first.
        moves = super().possibleMoves()
        moves.sort(key=self.remainingMoves)
        return moves


def backtracking_heuristic(knight):
    # Same backtracking algorithm as Objective 1; `knight.possibleMoves()` applies MRV.
    return backtracking(knight)
