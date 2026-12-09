# ==========================================================
# QUICK SORT   (divide and conquer)
# 1. Pick a PIVOT (we always pick the LAST song of the range).
# 2. PARTITION: move songs <= pivot to the left,
#               songs  > pivot to the right.
#    The pivot is now in its FINAL position.
# 3. Repeat for the left part and the right part.
# ==========================================================


def _partition(items, low, high, attribute):
    """Partition items[low..high] around the last element. Returns pivot's final index."""
    pivot_value = getattr(items[high], attribute)
    boundary = low - 1          # last position of the "<= pivot" group

    for j in range(low, high):
        if getattr(items[j], attribute) <= pivot_value:
            boundary += 1
            items[boundary], items[j] = items[j], items[boundary]

    # put the pivot right after the "<= pivot" group
    items[boundary + 1], items[high] = items[high], items[boundary + 1]

    return boundary + 1


def _quick_sort(items, low, high, attribute, steps, fixed, verbose):
    if low > high:
        return

    # a single song is already in its final place
    if low == high:
        fixed.add(low)
        return

    pivot_value = getattr(items[high], attribute)
    p = _partition(items, low, high, attribute)
    fixed.add(p)

    # remember this step for the diagram
    steps.append({
        "array": list(items),
        "low": low,
        "high": high,
        "pivot_index": p,
        "pivot_value": pivot_value,
        "fixed": set(fixed),
    })

    if verbose:
        values = [getattr(song, attribute) for song in items]
        print(f"  Range [{low}..{high}]  pivot = {pivot_value}  "
              f"-> pivot lands at index {p}")
        print(f"      {values}")

    _quick_sort(items, low, p - 1, attribute, steps, fixed, verbose)
    _quick_sort(items, p + 1, high, attribute, steps, fixed, verbose)


def quick_sort(songs, attribute="rating", verbose=True):
    """
    Sort songs (smallest first) by `attribute`.
    Returns (sorted_songs, steps).  The original list is not changed.
    """
    items = list(songs)
    steps = []
    _quick_sort(items, 0, len(items) - 1, attribute, steps, set(), verbose)
    return items, steps
