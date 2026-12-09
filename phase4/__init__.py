"""
Phase 4: Optimization using Greedy Algorithm and Dynamic Programming (0/1 Knapsack).
"""

from .dynamic_programming import knapsack_playlist
from .greedy import greedy_max_songs, greedy_playlist
from .playlist_bridge import to_queue, to_linked_list

# Shared duration limit state across Phase 4 components
_shared_duration_limit = None


def set_duration_limit(seconds):
    """Stores the user-selected duration limit in seconds for Phase 4."""
    global _shared_duration_limit
    if seconds is not None:
        _shared_duration_limit = int(seconds)


def get_duration_limit():
    """Returns the previously stored duration limit in seconds, or None if not set."""
    return _shared_duration_limit


def has_duration_limit():
    """Returns True if a duration limit has already been set."""
    return _shared_duration_limit is not None


__all__ = [
    "knapsack_playlist",
    "greedy_max_songs",
    "greedy_playlist",
    "to_queue",
    "to_linked_list",
    "set_duration_limit",
    "get_duration_limit",
    "has_duration_limit",
]
