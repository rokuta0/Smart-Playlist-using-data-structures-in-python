# Recursive traversal
def display_recursive(node):

    if node is None:
        return

    print(node.song)

    display_recursive(node.next)


# Iterative traversal
def display_iterative(node):

    current = node

    while current is not None:
        print(current.song)

        current = current.next