class Node:
    def __init__(self, song):
        self.song = song
        self.prev = None
        self.next = None


class DoublyLinkedPlaylist:

    def __init__(self):
        self.head = None
        self.tail = None

    # Add at end
    def append(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    # Add at beginning
    def prepend(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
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
        self.head.prev = None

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
        self.tail.next = None

        return removed

    # Delete by ID
    def delete(self, song_id):
        current = self.head

        while current is not None:

            if current.song.song_id == song_id:

                if current == self.head:
                    self.pop_first()
                    return

                if current == self.tail:
                    self.pop_last()
                    return

                current.prev.next = current.next
                current.next.prev = current.prev

                return

            current = current.next

    # Search
    def search(self, song_id):
        current = self.head

        while current is not None:

            if current.song.song_id == song_id:
                return current.song

            current = current.next

        return None

    # Forward traversal
    def display_forward(self):
        current = self.head

        while current is not None:
            print(current.song)
            current = current.next

    # Backward traversal
    def display_backward(self):
        current = self.tail

        while current is not None:
            print(current.song)
            current = current.prev