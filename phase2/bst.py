class BSTNode:
    def __init__(self, song):
        self.song = song
        self.left = None
        self.right = None


class SongBST:
    def __init__(self):
        self.root = None

    # -------------------------
    # INSERTION
    # -------------------------
    def insert(self, song):
        self.root = self._insert(self.root, song)

    def _insert(self, node, song):

        # If there is no node here,
        # create a new node.
        if node is None:
            return BSTNode(song)

        # Smaller song ID goes to the left.
        if song.song_id < node.song.song_id:
            node.left = self._insert(node.left, song)

        # Larger song ID goes to the right.
        elif song.song_id > node.song.song_id:
            node.right = self._insert(node.right, song)

        return node

    # -------------------------
    # SEARCH
    # -------------------------
    def search(self, song_id):

        current = self.root

        while current is not None:

            if song_id == current.song.song_id:
                return current.song

            elif song_id < current.song.song_id:
                current = current.left

            else:
                current = current.right

        return None

    # -------------------------
    # INORDER TRAVERSAL
    # -------------------------
    def inorder(self, node):

        if node is not None:
            self.inorder(node.left)
            print(node.song)
            self.inorder(node.right)

    # -------------------------
    # PREORDER TRAVERSAL
    # -------------------------
    def preorder(self, node):

        if node is not None:
            print(node.song)
            self.preorder(node.left)
            self.preorder(node.right)

    # -------------------------
    # POSTORDER TRAVERSAL
    # -------------------------
    def postorder(self, node):

        if node is not None:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.song)

    # -------------------------
    # DELETION
    # -------------------------
    def delete(self, song_id):
        self.root = self._delete(self.root, song_id)

    def _delete(self, node, song_id):

        if node is None:
            return None

        # Search on the left side
        if song_id < node.song.song_id:
            node.left = self._delete(node.left, song_id)

        # Search on the right side
        elif song_id > node.song.song_id:
            node.right = self._delete(node.right, song_id)

        # Song found
        else:

            # Case 1: No child
            if node.left is None and node.right is None:
                return None

            # Case 2: Only right child
            if node.left is None:
                return node.right

            # Case 3: Only left child
            if node.right is None:
                return node.left

            # Case 4: Two children
            successor = self._find_smallest(node.right)

            node.song = successor.song

            node.right = self._delete(
                node.right,
                successor.song.song_id
            )

        return node

    # Find the smallest node in a subtree
    def _find_smallest(self, node):

        current = node

        while current.left is not None:
            current = current.left

        return current