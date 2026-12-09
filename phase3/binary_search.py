# ==========================================================
# BINARY SEARCH
# Look at the MIDDLE song, then throw away half of the list.
# It ONLY works if the list is sorted by song_id.
# ==========================================================


def is_sorted_by_id(songs):
    """True if the song_ids are in increasing order."""
    for i in range(len(songs) - 1):
        if songs[i].song_id > songs[i + 1].song_id:
            return False
    return True


def binary_search(songs, target_id):
    """
    Returns (index, steps)
      index -> position of the song, or -1 if not found
      steps -> list of (low, mid, high) for every round (used for the diagram)
    """
    low = 0
    high = len(songs) - 1
    steps = []

    while low <= high:
        mid = (low + high) // 2
        steps.append((low, mid, high))

        mid_id = songs[mid].song_id
        print(f"  Step {len(steps)}: low={low}, mid={mid}, high={high}"
              f"  -> song_id at mid = {mid_id}")

        if mid_id == target_id:
            print("    MATCH")
            return mid, steps

        if target_id < mid_id:
            print(f"    {target_id} < {mid_id}  -> keep the LEFT half")
            high = mid - 1
        else:
            print(f"    {target_id} > {mid_id}  -> keep the RIGHT half")
            low = mid + 1

    print("  low > high -> nothing left to search")
    return -1, steps
