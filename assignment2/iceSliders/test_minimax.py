import numpy as np
import time

from game_state import game_state
from minimax_iceSliders import maximin

# Create initial game state
grid = np.zeros((5, 5), dtype=int)

init_state = game_state(
    grid,
    (0, 1),
    (3, 3),
    1
)

# Print legal moves
print("Initial board:")
print(init_state.get_grid())

print("Legal moves:", init_state.potential_moves())

# Run Minimax and measure time
start = time.perf_counter()

value, best_state = maximin(init_state)

end = time.perf_counter()

# Print results
print("Game value:", value)
print("Best move:", best_state.get_prev_player_location())
print("Runtime:", end - start, "seconds")

print("Best next board:")
print(best_state.get_grid())