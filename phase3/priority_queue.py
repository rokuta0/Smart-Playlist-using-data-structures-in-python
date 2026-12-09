# ==========================================================
# PRIORITY QUEUE  (built on top of the MaxHeap)
# A normal Queue serves songs in the order they arrived (FIFO).
# A Priority Queue serves the HIGHEST-RATED song first,
# no matter when it was added.
# ==========================================================

from phase3.heap import MaxHeap


class PriorityQueue:

    def __init__(self):
        self.heap = MaxHeap()

    def enqueue(self, song):
        """Add a song (the heap puts it in the right place)."""
        self.heap.insert(song)

    def dequeue(self):
        """Remove and return the highest-rated song."""
        return self.heap.extract_max()

    def peek(self):
        """Highest-rated song, without removing it."""
        return self.heap.peek()

    def is_empty(self):
        return self.heap.is_empty()

    def size(self):
        return self.heap.size()

    def in_priority_order(self):
        """
        List of songs, highest priority first, WITHOUT changing this queue.
        (We copy the heap and extract from the copy.)
        """
        copy = MaxHeap(verbose=False)
        copy.items = list(self.heap.items)

        order = []
        while not copy.is_empty():
            order.append(copy.extract_max())
        return order

    def display(self):
        if self.is_empty():
            print("Priority queue is empty")
            return

        print("  (front = highest priority)")
        for rank, song in enumerate(self.in_priority_order(), start=1):
            print(f"  {rank}. {song}")
