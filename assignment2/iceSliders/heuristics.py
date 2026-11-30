
def base_heuristic(curr_state):
    #[h(s)=p1_moves-p2_moves]
    
    original_player = curr_state.get_curr_player()

    # Count player 1 legal moves
    curr_state.set_curr_player(1)
    p1_moves = len(curr_state.potential_moves())

    # Count player 2 legal moves
    curr_state.set_curr_player(2)
    p2_moves = len(curr_state.potential_moves())

    # Restore the original player
    curr_state.set_curr_player(original_player)

    return p1_moves - p2_moves

def advanced_heuristic(curr_state):
    return 0
