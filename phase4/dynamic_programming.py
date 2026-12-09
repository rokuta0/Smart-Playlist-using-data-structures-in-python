# ==========================================================
# PHASE 4: DYNAMIC PROGRAMMING  -  0/1 KNAPSACK ALGORITHM
# Problem: Select the optimal combination of songs to fit within
#          a specified time limit (capacity) while maximizing
#          the total user rating (value).
#
# Formulation:
#   - Weight   : Song duration (seconds)
#   - Value    : Song rating (scaled by 10 for integer DP table indexing)
#   - Capacity : Maximum playlist duration (seconds)
#
# Recurrence Relation:
#   table[i][t] = max(
#       table[i - 1][t],                       # Option 1: Skip song i
#       table[i - 1][t - duration_i] + value_i  # Option 2: Include song i (if duration_i <= t)
#   )
#
# Complexity:
#   - Time  : O(n * W) where n is number of songs, W is budget in seconds
#   - Space : O(n * W) for the 2D memoization table
# ==========================================================


def knapsack_playlist(songs, budget_seconds, verbose=True):
    """
    Optimizes a playlist using the 0/1 Knapsack dynamic programming algorithm.

    Parameters:
        songs (list[Song]): List of available Song objects.
        budget_seconds (int): Maximum playlist duration in seconds (capacity).
        verbose (bool): Whether to print progress and optimization summary.

    Returns:
        dict:
            "songs"          -> List of selected Song objects in optimal subset
            "used"           -> Total duration used (in seconds)
            "total_duration" -> Total duration used (in seconds)
            "total_value"    -> Best total value from DP table (rating * 10)
            "total_rating"   -> Sum of ratings of selected songs
            "average_rating" -> Average rating of selected songs
            "table"          -> The full 2D DP table (list of rows)
            "path"           -> (row, col) coordinates visited during backtrack
            "songs_all"      -> List of all candidate songs evaluated
            "budget"         -> The maximum allowed duration (capacity)
    """
    n = len(songs)
    W = int(budget_seconds)

    if n == 0 or W <= 0:
        if verbose:
            print("\n[Dynamic Programming] Empty song list or zero/negative capacity.")
        return {
            "songs": [],
            "used": 0,
            "total_duration": 0,
            "total_value": 0,
            "total_rating": 0.0,
            "average_rating": 0.0,
            "table": [[0]],
            "path": [(0, 0)],
            "songs_all": list(songs),
            "budget": max(0, W),
        }

    # Value: rating scaled by 10 to ensure integer values for table lookup
    values = [int(round(song.rating * 10)) for song in songs]

    # ---- 1. Build the DP Table (Bottom-Up) ----
    # table[i][t] stores the max total value using a subset of the first i songs with capacity t
    table = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = songs[i - 1].duration
        value = values[i - 1]

        for t in range(W + 1):
            table[i][t] = table[i - 1][t]  # Choice 1: Skip song i

            if weight <= t:  # Choice 2: Include song i (if it fits)
                candidate = table[i - 1][t - weight] + value
                if candidate > table[i][t]:
                    table[i][t] = candidate

    # ---- 2. Trace Back to Identify the Selected Songs ----
    
    chosen = []
    path = []
    t = W

    for i in range(n, 0, -1):
        path.append((i, t))
        # If value changed from the row above, song (i - 1) was included
        if table[i][t] != table[i - 1][t]:
            chosen.append(songs[i - 1])
            t -= songs[i - 1].duration

    path.append((0, t))
    chosen.reverse()

    used = sum(song.duration for song in chosen)
    total_rating = round(sum(song.rating for song in chosen), 2)
    average_rating = round(total_rating / len(chosen), 2) if chosen else 0.0

    # ---- 3. Display the Selected Songs and Summary Metrics ----
    if verbose:
        print("\n========================================================")
        print("DYNAMIC PROGRAMMING - 0/1 KNAPSACK PLAYLIST OPTIMIZATION")
        print("========================================================")
        print("Parameters:")
        print(f"  - Total Candidates     : {n} songs")
        print(f"  - Capacity (Time Limit): {W}s ({W // 60}m {W % 60:02d}s)")
        print(f"  - Weight               : Song duration (seconds)")
        print(f"  - Value                : Song rating")
        print(f"  - DP Table Dimensions  : {n + 1} rows x {W + 1} columns\n")
        print(f"Selected Songs ({len(chosen)}):")
        if chosen:
            for idx, song in enumerate(chosen, start=1):
                mins = song.duration // 60
                secs = song.duration % 60
                print(f"  {idx:>2}. [{song.song_id}] {song.title} - {song.artist} ({song.genre})")
                print(f"      Duration: {song.duration}s ({mins}m {secs:02d}s) | Rating: {song.rating}")
        else:
            print("  (No songs fit within the given time limit)")

        print("\nOptimization Summary:")
        print(f"  - Selected Songs Count : {len(chosen)}")
        print(f"  - Total Duration       : {used}s ({used // 60}m {used % 60:02d}s) of {W}s limit")
        print(f"  - Total Rating         : {total_rating}")
        print(f"  - Average Rating       : {average_rating}")
        print("========================================================\n")

    return {
        "songs": chosen,
        "used": used,
        "total_duration": used,
        "total_value": table[n][W],
        "total_rating": total_rating,
        "average_rating": average_rating,
        "table": table,
        "path": path,
        "songs_all": list(songs),
        "budget": W,
    }
