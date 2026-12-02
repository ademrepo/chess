# Objective 2: Knight's Tour solved by backtracking with the MRV heuristic
# (Chapter 3, Section 3.3.2.1: Minimum-Remaining-Values / "fail-first").

from knight_csp import legal_knight_moves


def remaining_moves(move, assignment):
    # Number of legal unvisited moves left after playing `move` (MRV).
    return len([n for n in legal_knight_moves(move) if n not in assignment])


def backtracking_heuristic(knight):
    if len(knight.assignment) == 64:
        return knight
    # Order candidate moves using MRV: fewest remaining legal moves first.
    all_possible_moves = knight.possibleMoves()
    all_possible_moves.sort(key=lambda move: remaining_moves(move, knight.assignment))

    for move in all_possible_moves:
        if knight.consistent(move):
            knight.addMove(move)
            result = backtracking_heuristic(knight)
            if result is not None:
                return result
            knight.removeMove()

    return None
