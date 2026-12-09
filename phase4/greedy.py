# ==========================================================
# PHASE 4: GREEDY OPTIMIZATION  -  MAXIMUM SONGS SELECTION
# Problem: Select the maximum possible number of songs that fit
#          within a specified duration limit (budget).
#
# Greedy Strategy:
#   1. Sort songs in ascending order of duration (shortest first).
#      For equal durations, tie-break by higher rating first.
#   2. Greedily pick each song from shortest to longest as long
#      as it fits within the remaining duration limit.
#
# Complexity:
#   - Time  : O(n log n) for merge sort + O(n) for greedy scan
#   - Space : O(n) for storing sorted order and selected songs
# ==========================================================

from phase3.merge_sort import merge_sort


def greedy_max_songs(songs, budget_seconds, verbose=True):
    """
    Selects as many songs as possible without exceeding the duration limit.

    Parameters:
        songs (list[Song]): List of available Song objects.
        budget_seconds (int | float): Maximum allowed playlist duration in seconds.
        verbose (bool): Whether to print progress and optimization summary.

    Returns:
        dict:
            "songs"          -> List of selected Song objects (max count)
            "used"           -> Total duration used (seconds)
            "total_duration" -> Total duration used (seconds)
            "count"          -> Maximum number of songs selected
            "unused"         -> Remaining unused time (seconds)
            "skipped"        -> List of candidate songs that were skipped
            "ordered"        -> All candidate songs sorted shortest first
            "steps"          -> List of (song, "take" | "skip") for visualization
            "budget"         -> The maximum allowed duration limit
    """
    budget_seconds = int(budget_seconds)
    if not songs or budget_seconds <= 0:
        if verbose:
            print("\n[Greedy Algorithm] Empty song list or zero/negative duration limit.")
        return {
            "songs": [],
            "used": 0,
            "total_duration": 0,
            "count": 0,
            "unused": max(0, budget_seconds),
            "skipped": list(songs) if songs else [],
            "ordered": list(songs) if songs else [],
            "steps": [],
            "budget": max(0, budget_seconds),
        }

    # 1. Sort: Primary key = duration (ascending), Secondary key = rating (descending)
    best_rating_first, _ = merge_sort(list(songs), attribute="rating", verbose=False)
    best_rating_first.reverse()
    ordered, _ = merge_sort(best_rating_first, attribute="duration", verbose=False)

    chosen = []
    skipped = []
    steps = []
    used = 0

    if verbose:
        print("\n========================================================")
        print("GREEDY ALGORITHM - MAXIMUM SONGS PLAYLIST OPTIMIZATION")
        print("========================================================")
        print("Parameters:")
        print(f"  - Total Candidates     : {len(ordered)} songs")
        print(f"  - Duration Limit       : {budget_seconds}s ({budget_seconds // 60}m {budget_seconds % 60:02d}s)")
        print("  - Greedy Strategy      : Pick shortest songs first (tie-break: higher rating)\n")
        print("Selection Process:")

    # 2. Greedily select songs that fit within the duration limit
    stopped = False
    for song in ordered:
        if not stopped and (used + song.duration <= budget_seconds):
            used += song.duration
            chosen.append(song)
            steps.append((song, "take"))
            if verbose:
                mins = song.duration // 60
                secs = song.duration % 60
                print(f"  [TAKE] #{song.song_id:<3} '{song.title}' ({song.duration}s / {mins}m {secs:02d}s) "
                      f"-> used {used}s / {budget_seconds}s")
        else:
            # Mark as skipped because it exceeds remaining duration limit
            skipped.append(song)
            steps.append((song, "skip"))
            if verbose and not stopped:
                print(f"  [STOP] #{song.song_id:<3} '{song.title}' ({song.duration}s) exceeds remaining time "
                      f"({used}s + {song.duration}s > {budget_seconds}s)")
                print("         Remaining songs are longer than the available budget; skipping remaining.")
                stopped = True

    unused = budget_seconds - used
    total_rating = round(sum(s.rating for s in chosen), 2)
    avg_rating = round(total_rating / len(chosen), 2) if chosen else 0.0

    # 3. Display the selected songs, total duration, max song count, and unused time
    if verbose:
        print(f"\nSelected Songs ({len(chosen)}):")
        if chosen:
            for idx, song in enumerate(chosen, start=1):
                mins = song.duration // 60
                secs = song.duration % 60
                print(f"  {idx:>2}. [{song.song_id}] {song.title} - {song.artist} ({song.genre})")
                print(f"      Duration: {song.duration}s ({mins}m {secs:02d}s) | Rating: {song.rating}")
        else:
            print("  (No songs fit within the given duration limit)")

        print("\nGreedy Optimization Summary:")
        print(f"  - Maximum Song Count   : {len(chosen)} songs")
        print(f"  - Total Duration Used  : {used}s ({used // 60}m {used % 60:02d}s) of {budget_seconds}s limit")
        print(f"  - Unused Time          : {unused}s ({unused // 60}m {unused % 60:02d}s)")
        print(f"  - Skipped Songs Count  : {len(skipped)} songs")
        print(f"  - Total Rating         : {total_rating} (Avg: {avg_rating})")
        print("========================================================\n")

    return {
        "songs": chosen,
        "used": used,
        "total_duration": used,
        "count": len(chosen),
        "unused": unused,
        "skipped": skipped,
        "ordered": ordered,
        "steps": steps,
        "budget": budget_seconds,
    }


# Convenience alias matching project naming conventions
greedy_playlist = greedy_max_songs
