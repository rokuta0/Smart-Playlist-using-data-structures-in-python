# ==========================================================
# LINEAR SEARCH
# Check the songs one by one, from the first to the last,
# until we find the song_id we want.
# Works on ANY list (sorted or unsorted).
# ==========================================================


def linear_search(songs, target_id):
    """
    Returns (index, checked)
      index   -> position of the song, or -1 if it is not in the list
      checked -> list of every index we looked at (used for the diagram)
    """
    checked = []

    for index, song in enumerate(songs):
        checked.append(index)

        print(f"  Step {len(checked)}: index {index} -> song_id {song.song_id}", end="")

        if song.song_id == target_id:
            print("   MATCH")
            return index, checked

        print("   no match")

    return -1, checked
