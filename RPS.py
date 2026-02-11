import random

def player(prev_play, opponent_history=[], my_history=[]):

    # Store opponent move
    if prev_play != "":
        opponent_history.append(prev_play)

    # First move random
    if len(opponent_history) == 0:
        move = random.choice(["R","P","S"])
        my_history.append(move)
        return move

    # Return the counter move
    def counter(move):
        return {"R":"P","P":"S","S":"R"}[move]


    # Strategy for Quincy
    pattern_length = 4
    if len(opponent_history) > pattern_length:
        last_pattern = "".join(opponent_history[-pattern_length:])
        history_string = "".join(opponent_history)

        possible_next = []

        for i in range(len(history_string) - pattern_length):
            if history_string[i:i+pattern_length] == last_pattern:
                possible_next.append(history_string[i+pattern_length])

        if possible_next:
            prediction = max(set(possible_next), key=possible_next.count)
            move = counter(prediction)
            my_history.append(move)
            return move


    # Strategy for Abbey
    if len(my_history) > 5:
        my_pattern = "".join(my_history[-4:])
        my_string = "".join(my_history)

        my_next = []

        for i in range(len(my_string) - 4):
            if my_string[i:i+4] == my_pattern:
                my_next.append(my_string[i+4])

        if my_next:
            predicted_my_move = max(set(my_next), key=my_next.count)
            abbey_counter = counter(predicted_my_move)
            move = counter(abbey_counter)
            my_history.append(move)
            return move

    # Strategy for Kris
    if len(my_history) > 0:
        last_my_move = my_history[-1]
        predicted_kris_move = counter(last_my_move)
        move = counter(predicted_kris_move)
        my_history.append(move)
        return move

    # Strategy for Mrugesh
    most_common = max(set(opponent_history), key=opponent_history.count)
    move = counter(most_common)
    my_history.append(move)
    return move
