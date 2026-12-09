# ==========================================================
# MERGE SORT   (divide and conquer)
# 1. DIVIDE : split the list in half again and again
#             until every piece has only 1 song.
# 2. MERGE  : join the pieces back together in sorted order.
# ==========================================================


def _show(songs, attribute):
    return [getattr(song, attribute) for song in songs]


def _merge(left, right, attribute):
    """Merge two already-sorted lists into one sorted list."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if getattr(left[i], attribute) <= getattr(right[j], attribute):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # one side is finished, copy whatever is left of the other side
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def _sort(items, start, depth, attribute, verbose):
    """
    Sorts `items` and returns a 'node' describing what happened.
    The nodes form a tree, and the visualizer draws that tree.
    """
    node = {
        "lo": start,                      # where this piece starts in the full list
        "hi": start + len(items),         # where it ends
        "depth": depth,
        "before": items,                  # the piece before sorting
        "after": items,                   # the piece after sorting
        "left": None,
        "right": None,
    }

    # base case: 0 or 1 song is already sorted
    if len(items) <= 1:
        return node

    middle = len(items) // 2
    left_part = items[:middle]
    right_part = items[middle:]

    if verbose:
        print(f"{'    ' * depth}SPLIT {_show(items, attribute)} -> "
              f"{_show(left_part, attribute)} | {_show(right_part, attribute)}")

    node["left"] = _sort(left_part, start, depth + 1, attribute, verbose)
    node["right"] = _sort(right_part, start + middle, depth + 1, attribute, verbose)

    node["after"] = _merge(node["left"]["after"], node["right"]["after"], attribute)

    if verbose:
        print(f"{'    ' * depth}MERGE {_show(node['left']['after'], attribute)} + "
              f"{_show(node['right']['after'], attribute)} -> "
              f"{_show(node['after'], attribute)}")

    return node


def merge_sort(songs, attribute="song_id", verbose=True):
    """
    Sort songs (smallest first) by `attribute`, e.g. "song_id" or "rating".
    Returns (sorted_songs, tree).  The original list is not changed.
    """
    tree = _sort(list(songs), 0, 0, attribute, verbose)
    return tree["after"], tree
