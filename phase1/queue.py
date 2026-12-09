class Queue:

    def __init__(self):
        self.items = []

    # Add song to queue
    def enqueue(self, song):
        self.items.append(song)

    # Remove first song
    def dequeue(self):
        if self.is_empty():
            return None

        return self.items.pop(0)

    # View first song
    def front(self):
        if self.is_empty():
            return None

        return self.items[0]

    # Check empty
    def is_empty(self):
        return len(self.items) == 0

    # Display queue
    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return

        for song in self.items:
            print(song)