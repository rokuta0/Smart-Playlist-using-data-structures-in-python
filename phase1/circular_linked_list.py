class Node:
    def __init__(self, song):
        self.song = song
        self.next = None


class CircularLinkedPlaylist:

    def __init__(self):
        self.head = None
        self.tail = None

    # Add at end
    def append(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

            new_node.next = self.head
            return

        new_node.next = self.head
        self.tail.next = new_node
        self.tail = new_node

    # Add at beginning
    def prepend(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

            new_node.next = self.head
            return

        new_node.next = self.head
        self.head = new_node
        self.tail.next = self.head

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
        self.tail.next = self.head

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

    # Display
    def display(self):
        if self.head is None:
            return

        current = self.head

        while True:
            print(current.song)

            current = current.next

            if current == self.head:
                break