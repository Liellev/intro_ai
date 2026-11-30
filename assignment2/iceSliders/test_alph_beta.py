import numpy as np

from game_state import game_state
import minimax_iceSliders as mm
import alpha_beta_iceSliders as ab


test_cases = [
    ((3, 3), (0, 0), (2, 2), 1),
    ((3, 3), (1, 1), (0, 0), 1),
    ((4, 4), (0, 0), (3, 3), 1),
    ((4, 5), (1, 1), (3, 4), 1),
    ((5, 5), (0, 1), (3, 3), 1),
    ((3, 3), (0, 0), (2, 2), 2),
    ((4, 4), (0, 0), (3, 3), 2),
    ((2, 2), (0, 0), (1, 1), 1),
((2, 2), (0, 0), (1, 1), 2)
]


for i, (size, p1, p2, turn) in enumerate(test_cases, 1):

    grid = np.zeros(size, dtype=int)
    state = game_state(grid, p1, p2, turn)

    if turn == 1:
        expected, _ = mm.maximin(state)
        actual, best_state = ab.alphabeta_max(state)
        opponent = mm.minimax
    else:
        expected, _ = mm.minimax(state)
        actual, best_state = ab.alphabeta_min(state)
        opponent = mm.maximin

    assert expected == actual, f"Test {i}: Wrong value"

    if state.is_terminal():
        assert best_state is None
    else:
        assert best_state is not None

        best_move = best_state.get_prev_player_location()

        assert best_move in state.potential_moves()

        move_value, _ = opponent(best_state)

        assert move_value == expected, "Non-optimal move"

    print(f"Test {i} PASSED | Board: {size} | "
          f"Player: {turn} | Value: {actual}")


print("\nAll tests passed!")