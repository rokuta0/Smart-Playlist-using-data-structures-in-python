class Stack:

    def __init__(self):
        self.items = []

    # Push
    def push(self, song):
        self.items.append(song)

    # Pop
    def pop(self):
        if self.is_empty():
            return None

        return self.items.pop()

    # Peek
    def peek(self):
        if self.is_empty():
            return None

        return self.items[-1]

    # Check empty
    def is_empty(self):
        return len(self.items) == 0

    # Display
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return

        for song in reversed(self.items):
            print(song)











