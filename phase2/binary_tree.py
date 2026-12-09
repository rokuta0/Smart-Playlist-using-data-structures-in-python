import matplotlib.pyplot as plt


class TreeNode:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:

    def __init__(self):
        self.root = None

    # ==========================================
    # PREORDER
    # Root → Left → Right
    # ==========================================

    def preorder(self, node, result=None):

        if result is None:
            result = []

        if node is not None:
            result.append(node.data)

            self.preorder(node.left, result)
            self.preorder(node.right, result)

        return result

    # ==========================================
    # INORDER
    # Left → Root → Right
    # ==========================================

    def inorder(self, node, result=None):

        if result is None:
            result = []

        if node is not None:
            self.inorder(node.left, result)

            result.append(node.data)

            self.inorder(node.right, result)

        return result

    # ==========================================
    # POSTORDER
    # Left → Right → Root
    # ==========================================

    def postorder(self, node, result=None):

        if result is None:
            result = []

        if node is not None:
            self.postorder(node.left, result)
            self.postorder(node.right, result)

            result.append(node.data)

        return result

    # ==========================================
    # FIND NODE POSITIONS
    # ==========================================

    def _get_positions(self):

        positions = {}
        counter = [0]

        def assign_position(node, depth):

            if node is None:
                return

            # Left subtree first
            assign_position(node.left, depth + 1)

            # Assign x position
            positions[node] = (counter[0], -depth)

            counter[0] += 1

            # Right subtree
            assign_position(node.right, depth + 1)

        assign_position(self.root, 0)

        return positions

    # ==========================================
    # DRAW TREE
    # ==========================================

    def display_traversal(self, traversal, traversal_name):

        if self.root is None:
            print("Tree is empty.")
            return

        positions = self._get_positions()

        # Map node value → traversal number
        order = {}

        for i, value in enumerate(traversal, start=1):
            order[value] = i

        plt.figure(figsize=(10, 6))

        # --------------------------------------
        # Draw connections
        # --------------------------------------

        for node, (x, y) in positions.items():

            if node.left is not None:

                child_x, child_y = positions[node.left]

                plt.plot(
                    [x, child_x],
                    [y, child_y],
                    linewidth=2
                )

            if node.right is not None:

                child_x, child_y = positions[node.right]

                plt.plot(
                    [x, child_x],
                    [y, child_y],
                    linewidth=2
                )

        # --------------------------------------
        # Draw nodes
        # --------------------------------------

        for node, (x, y) in positions.items():

            number = order[node.data]

            plt.text(
                x,
                y,
                f"{number}\n{node.data}",
                ha="center",
                va="center",
                fontsize=12
            )

        plt.title(
            f"{traversal_name} Traversal\n"
            f"Numbers show visit order"
        )

        plt.axis("off")

        plt.tight_layout()

        plt.show()