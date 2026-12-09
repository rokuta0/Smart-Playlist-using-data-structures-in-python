# ==========================================================
# MAX HEAP  (based on song rating)
# A heap is a COMPLETE binary tree stored in a list.
# For the song at index i:
#       parent      = (i - 1) // 2
#       left child  = 2 * i + 1
#       right child = 2 * i + 2
# Max-heap rule: every parent has a rating >= its children,
# so the highest-rated song is always at index 0 (the root).
# ==========================================================


class MaxHeap:

    def __init__(self, verbose=True):
        self.items = []          # the heap, stored as a list of songs
        self.verbose = verbose   # print the swaps?

    # ---------- small helpers ----------

    def _rating(self, index):
        return self.items[index].rating

    def _swap(self, i, j):
        self.items[i], self.items[j] = self.items[j], self.items[i]

    def _say(self, text):
        if self.verbose:
            print(text)

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0

    # ---------- heapify up (used by insert) ----------

    def _heapify_up(self, index):
        """Move a song UP while it is rated higher than its parent."""
        while index > 0:
            parent = (index - 1) // 2

            if self._rating(index) > self._rating(parent):
                self._say(f"    swap {self.items[index].song_id} (rating {self._rating(index)})"
                          f" with parent {self.items[parent].song_id} (rating {self._rating(parent)})")
                self._swap(index, parent)
                index = parent
            else:
                break

    # ---------- heapify down (used by extract_max and build_heap) ----------

    def _heapify_down(self, index):
        """Move a song DOWN while a child is rated higher than it."""
        n = len(self.items)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < n and self._rating(left) > self._rating(largest):
                largest = left

            if right < n and self._rating(right) > self._rating(largest):
                largest = right

            if largest == index:
                break

            self._say(f"    swap {self.items[index].song_id} (rating {self._rating(index)})"
                      f" with child {self.items[largest].song_id} (rating {self._rating(largest)})")
            self._swap(index, largest)
            index = largest

    # ---------- main operations ----------

    def insert(self, song):
        """Add at the end, then heapify up."""
        self._say(f"  INSERT {song.song_id} (rating {song.rating})")
        self.items.append(song)
        self._heapify_up(len(self.items) - 1)

    def peek(self):
        """Look at the highest-rated song without removing it."""
        if self.is_empty():
            return None
        return self.items[0]

    def extract_max(self):
        """Remove and return the highest-rated song (the root)."""
        if self.is_empty():
            return None

        top = self.items[0]
        last = self.items.pop()          # take the last song out

        if self.items:                   # still songs left?
            self.items[0] = last         # put it at the root
            self._say(f"  EXTRACT MAX -> {top.song_id} removed, "
                      f"{last.song_id} moved to the root")
            self._heapify_down(0)        # let it sink to its place
        else:
            self._say(f"  EXTRACT MAX -> {top.song_id} removed (heap is now empty)")

        return top

    def build_heap(self, songs):
        """
        Turn a plain list into a heap in one go ("heapify").
        Start from the last parent and heapify DOWN each one.
        """
        self.items = list(songs)

        last_parent = len(self.items) // 2 - 1
        for index in range(last_parent, -1, -1):
            self._say(f"  heapify down from index {index}")
            self._heapify_down(index)

    # ---------- display ----------

    def display(self):
        if self.is_empty():
            print("Heap is empty")
            return

        print("  Array :", [f"{s.song_id}({s.rating})" for s in self.items])

        for i, song in enumerate(self.items):
            children = []
            for c in (2 * i + 1, 2 * i + 2):
                if c < len(self.items):
                    children.append(f"{self.items[c].song_id}({self.items[c].rating})")
            if children:
                print(f"  {song.song_id}({song.rating}) -> children: {', '.join(children)}")
