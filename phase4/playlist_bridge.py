# ==========================================================
# PLAYLIST BRIDGE
# Lets a Phase 4 result (a plain list of songs) be loaded into the
# playlist structures you ALREADY built in Phase 1, so the existing
# playlist features (display, search, pop, drawing...) work on it.
# The Phase 1 classes are used exactly as they are.
# ==========================================================


def to_queue(songs):
    """Phase 1 Queue: songs play in the order they were chosen."""
    from phase1.queue import Queue

    queue = Queue()
    for song in songs:
        queue.enqueue(song)
    return queue


def to_linked_list(songs):
    """Phase 1 Singly Linked List playlist."""
    from phase1.singly_linked_list import SinglyLinkedPlaylist

    playlist = SinglyLinkedPlaylist()
    for song in songs:
        playlist.append(song)
    return playlist
