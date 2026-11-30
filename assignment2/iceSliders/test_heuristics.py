
import numpy as np

from game_state import game_state
from heuristics import base_heuristic


test_cases = [
    # P1 location, P2 location, broken cells, expected score

    # Test 1: Player 1 has an advantage
    ((2, 2), (0, 0), [], 2),

    # Test 2: Player 2 has an advantage
    ((0, 0), (2, 2), [], -2),

    # Test 3: Equal number of moves
    ((0, 0), (4, 4), [], 0),

    # Test 4: Player 1 is blocked
    ((0, 0), (4, 4), [(0, 1), (1, 0)], -2),

    # Test 5: Player 2 is blocked
    ((0, 0), (4, 4), [(3, 4), (4, 3)], 2),

    # Test 6: Both players are blocked
    ((0, 0), (4, 4),
     [(0, 1), (1, 0), (3, 4), (4, 3)], 0)
]


for i, (p1, p2, blocked, expected) in enumerate(test_cases, 1):

    for turn in (1, 2):

        grid = np.zeros((5, 5), dtype=int)

        for cell in blocked:
            grid[cell] = 1

        state = game_state(grid, p1, p2, turn)

        # Save original state
        original_grid = state.get_grid().copy()
        original_locations = state.get_player_locations().copy()

        # Run heuristic
        actual = base_heuristic(state)

        # Check correctness
        assert actual == expected, (
            f"Test {i}: Expected {expected}, got {actual}"
        )

        # Check that the state was not modified
        assert state.get_curr_player() == turn
        assert np.array_equal(state.get_grid(), original_grid)
        assert state.get_player_locations() == original_locations

        print(
            f"Test {i} PASSED | "
            f"Turn: {turn} | "
            f"Heuristic: {actual}"
        )


print("\nAll heuristic tests passed!")
