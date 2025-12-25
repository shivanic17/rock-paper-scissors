# RPS.py

def player(prev_play, opponent_history=[], play_order={}):
    """
    A Rock, Paper, Scissors player that uses n-gram pattern matching 
    (Markov Chain) to predict the opponent's next move.
    """
    
    # 1. Handle the start of a new match
    # If prev_play is an empty string, it's the first game of a match.
    # We clear the play_order dictionary to avoid carrying over logic 
    # from a previous opponent (e.g., don't use Quincy's patterns against Abbey).
    if not prev_play:
        prev_play = 'R'
        opponent_history.clear()
        play_order.clear()

    # 2. Track history
    opponent_history.append(prev_play)

    # 3. Define the prediction logic
    # We will look at the last 'n' moves to predict the next one.
    # n=5 is a sweet spot for these specific bots.
    n = 5
    prediction = "P" # Default fallback move

    # We need at least n+1 moves to start building patterns
    if len(opponent_history) > n:
        
        # --- TRAINING PHASE ---
        # Take the sequence of the last n moves (including the one just played)
        # Example: If history is [... R, P, P, S, R], pattern is "RPPSR"
        last_pattern = "".join(opponent_history[-n:])
        
        # Update the frequency count for this pattern
        if last_pattern in play_order:
            play_order[last_pattern] += 1
        else:
            play_order[last_pattern] = 1

        # --- PREDICTION PHASE ---
        # Look at the sequence of the *current* last n-1 moves
        # We want to guess what completes this pattern.
        current_pattern = "".join(opponent_history[-(n-1):])
        
        # Generate possible next sequences
        potential_moves = [
            current_pattern + "R",
            current_pattern + "P",
            current_pattern + "S"
        ]

        # Find which potential sequence has appeared most frequently in the past
        sub_order = {
            k: play_order.get(k, 0)
            for k in potential_moves
        }

        # Get the key with the highest value
        prediction_sequence = max(sub_order, key=sub_order.get)
        
        # The last character of that sequence is our predicted opponent move
        predicted_move = prediction_sequence[-1]
        
        # --- COUNTER PHASE ---
        # Determine the winner against the predicted move
        ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
        prediction = ideal_response[predicted_move]

    return prediction