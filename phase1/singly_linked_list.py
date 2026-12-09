class Node:
    def __init__(self, song):
        self.song = song
        self.next = None


class SinglyLinkedPlaylist:

    def __init__(self):
        self.head = None

    
    def append(self, song):
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    
    def prepend(self, song):
        new_node = Node(song)
        new_node.next = self.head
        self.head = new_node

    
    def insert(self, song, position):
        new_node = Node(song)

        if position == 0:
            self.prepend(song)
            return

        current = self.head

        for _ in range(position - 1):
            if current is None:
                return
            current = current.next

        if current is None:
            return

        new_node.next = current.next
        current.next = new_node

    
    def delete(self, song_id):
        if self.head is None:
            return

        if self.head.song.song_id == song_id:
            self.head = self.head.next
            return

        current = self.head

        while current.next is not None:
            if current.next.song.song_id == song_id:
                current.next = current.next.next
                return

            current = current.next

    # Remove first song
    def pop_first(self):
        if self.head is None:
            return None

        removed = self.head.song
        self.head = self.head.next

        return removed

    # Remove last song
    def pop_last(self):
        if self.head is None:
            return None

        if self.head.next is None:
            removed = self.head.song
            self.head = None
            return removed

        current = self.head

        while current.next.next is not None:
            current = current.next

        removed = current.next.song
        current.next = None

        return removed

    # Search song
    def search(self, song_id):
        current = self.head

        while current is not None:
            if current.song.song_id == song_id:
                return current.song

            current = current.next

        return None

    # Display playlist
    def display(self):
        current = self.head

        while current is not None:
            print(current.song)
            current = current.next