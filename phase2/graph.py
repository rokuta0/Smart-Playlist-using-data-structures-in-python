import matplotlib.pyplot as plt
import math


class SongGraph:

    def __init__(self):
        self.graph = {}

    # ==========================================
    # ADD SONG / VERTEX
    # ==========================================

    def add_song(self, song):

        if song not in self.graph:
            self.graph[song] = []

    # ==========================================
    # ADD CONNECTION / EDGE
    # ==========================================

    def add_connection(self, song1, song2):

        if song1 not in self.graph:
            self.graph[song1] = []

        if song2 not in self.graph:
            self.graph[song2] = []

        self.graph[song1].append(song2)
        self.graph[song2].append(song1)

    # ==========================================
    # DISPLAY ADJACENCY LIST
    # ==========================================

    def display_connections(self):

        print("\nAdjacency List:")

        for song in self.graph:

            connections = ", ".join(self.graph[song])

            print(f"{song} → {connections}")

    # ==========================================
    # DRAW GRAPH
    # ==========================================

    def display_graph(self, traversal=None, traversal_name="Graph"):

        if not self.graph:
            print("Graph is empty.")
            return

        songs = list(self.graph.keys())

        number_of_songs = len(songs)

        positions = {}

        # --------------------------------------
        # Arrange nodes in a circle
        # --------------------------------------

        for i, song in enumerate(songs):

            angle = (2 * math.pi * i) / number_of_songs

            x = math.cos(angle)
            y = math.sin(angle)

            positions[song] = (x, y)

        plt.figure(figsize=(9, 7))

        # --------------------------------------
        # Draw edges
        # --------------------------------------

        already_drawn = set()

        for song in self.graph:

            x1, y1 = positions[song]

            for neighbour in self.graph[song]:

                x2, y2 = positions[neighbour]

                edge = tuple(sorted([song, neighbour]))

                if edge not in already_drawn:

                    plt.plot(
                        [x1, x2],
                        [y1, y2],
                        linewidth=1.5
                    )

                    already_drawn.add(edge)

        # --------------------------------------
        # Traversal order
        # --------------------------------------

        order = {}

        if traversal is not None:

            for i, song in enumerate(traversal, start=1):
                order[song] = i

        # --------------------------------------
        # Draw nodes
        # --------------------------------------

        for song, (x, y) in positions.items():

            if song in order:

                label = f"{order[song]}\n{song}"

            else:

                label = song

            plt.text(
                x,
                y,
                label,
                ha="center",
                va="center",
                fontsize=10
            )

        plt.title(
            f"{traversal_name}\n"
            "Numbers show visit order"
        )

        plt.axis("off")

        plt.tight_layout()

        plt.show()