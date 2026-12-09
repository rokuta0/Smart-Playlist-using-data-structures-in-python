class Node:
    def __init__(self, song):
        self.song = song
        self.prev = None
        self.next = None


class CircularDoublyPlaylist:

    def __init__(self):
        self.head = None
        self.tail = None

    # Add at end
    def append(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

            new_node.next = new_node
            new_node.prev = new_node

            return

        new_node.prev = self.tail
        new_node.next = self.head

        self.tail.next = new_node
        self.head.prev = new_node

        self.tail = new_node

    # Add at beginning
    def prepend(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

            new_node.next = new_node
            new_node.prev = new_node

            return

        new_node.next = self.head
        new_node.prev = self.tail

        self.head.prev = new_node
        self.tail.next = new_node

        self.head = new_node

    # Remove first
    def pop_first(self):
        if self.head is None:
            return None

        removed = self.head.song

        if self.head == self.tail:
            self.head = None
            self.tail = None
            return removed

        self.head = self.head.next

        self.head.prev = self.tail
        self.tail.next = self.head

        return removed

    # Remove last
    def pop_last(self):
        if self.tail is None:
            return None

        removed = self.tail.song

        if self.head == self.tail:
            self.head = None
            self.tail = None
            return removed

        self.tail = self.tail.prev

        self.tail.next = self.head
        self.head.prev = self.tail

        return removed

    # Search
    def search(self, song_id):
        if self.head is None:
            return None

        current = self.head

        while True:

            if current.song.song_id == song_id:
                return current.song

            current = current.next

            if current == self.head:
                break

        return None

    # Forward traversal
    def display_forward(self):
        if self.head is None:
            return

        current = self.head

        while True:
            print(current.song)

            current = current.next

            if current == self.head:
                break

    # Backward traversal
    def display_backward(self):
        if self.tail is None:
            return

        current = self.tail

        while True:
            print(current.song)

            current = current.prev

            if current == self.tail:
                break