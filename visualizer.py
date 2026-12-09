import math
from collections import deque

import matplotlib.pyplot as plt

from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Patch
# ---------------------------------------------------------------
# Colours
# ---------------------------------------------------------------
BOX_FILL = "#dbeafe"
BOX_EDGE = "#1d4ed8"
NODE_FILL = "#fef3c7"
NODE_EDGE = "#b45309"
ARROW = "#374151"
HIGHLIGHT = "#dc2626"
START_EDGE = "#16a34a"


def _song_label(song, max_len=11):
    """Turn a Song object into a short 'id\\ntitle' label."""
    sid = getattr(song, "song_id", None)
    title = (
        getattr(song, "title", None)
        or getattr(song, "name", None)
        or getattr(song, "song_name", None)
    )
    if sid is None:
        text = str(song)
        return text if len(text) <= 16 else text[:15] + "…"
    if title:
        title = str(title)
        if len(title) > max_len:
            title = title[: max_len - 1] + "…"
        return f"{sid}\n{title}"
    return str(sid)


def _new_axes(width, height, title):
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.axis("off")
    return fig, ax


def _arrow(ax, start, end, style="->", color=ARROW, rad=0.0, lw=1.8):
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops=dict(
            arrowstyle=style,
            color=color,
            lw=lw,
            connectionstyle=f"arc3,rad={rad}",
            shrinkA=0,
            shrinkB=0,
        ),
    )


def _box(ax, x, y, w, h, text, fill=BOX_FILL, edge=BOX_EDGE, fontsize=9):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.02,rounding_size=0.1",
            facecolor=fill, edgecolor=edge, linewidth=2,
        )
    )
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize)


# ---------------------------------------------------------------
# LINKED LISTS
# ---------------------------------------------------------------
def _collect_nodes(head):
    """Walk a list from head. Stops if we come back around (circular)."""
    nodes, seen, cur = [], set(), head
    while cur is not None and id(cur) not in seen:
        seen.add(id(cur))
        nodes.append(cur)
        cur = getattr(cur, "next", None)
    return nodes


def _draw_linked_list(head, title, doubly=False, circular=False):
    nodes = _collect_nodes(head)
    if not nodes:
        print("List is empty - nothing to draw.")
        return

    w, h, gap = 2.0, 1.1, 1.3
    n = len(nodes)
    fig, ax = _new_axes(max(8, n * 2.0), 4.5, title)

    centers = []
    for i, node in enumerate(nodes):
        x = i * (w + gap)
        _box(ax, x, 0, w, h, _song_label(node.song))
        centers.append(x + w / 2)

    # arrows between neighbours
    for i in range(n - 1):
        x1 = i * (w + gap) + w
        x2 = (i + 1) * (w + gap)
        _arrow(ax, (x1, h / 2), (x2, h / 2), style="<->" if doubly else "->")

    last_right = (n - 1) * (w + gap) + w

    if circular:
        # next pointer: last -> first (curve below)
        _arrow(ax, (centers[-1], 0), (centers[0], 0), rad=-0.3, color=HIGHLIGHT)
        if doubly:
            # prev pointer: first -> last (curve above)
            _arrow(ax, (centers[0], h), (centers[-1], h), rad=-0.3, color=HIGHLIGHT)
    else:
        ax.text(last_right + 0.9, h / 2, "NULL", ha="center", va="center",
                fontsize=10, color="gray")
        _arrow(ax, (last_right, h / 2), (last_right + 0.5, h / 2))
        if doubly:
            ax.text(-0.9, h / 2, "NULL", ha="center", va="center",
                    fontsize=10, color="gray")

    # HEAD marker
    ax.annotate("HEAD", xy=(centers[0], h), xytext=(centers[0], h + 0.9),
                ha="center", fontsize=10, fontweight="bold", color=START_EDGE,
                arrowprops=dict(arrowstyle="->", color=START_EDGE, lw=2))

    ax.set_xlim(-2, last_right + 2)
    ax.set_ylim(-1.8, h + 2.0)
    plt.tight_layout()
    plt.show()


def draw_singly_linked_list(head):
    _draw_linked_list(head, "Singly Linked List")


def draw_doubly_linked_list(head):
    _draw_linked_list(head, "Doubly Linked List", doubly=True)


def draw_circular_linked_list(head):
    _draw_linked_list(head, "Circular Linked List", circular=True)


def draw_circular_doubly_linked_list(head):
    _draw_linked_list(head, "Circular Doubly Linked List", doubly=True, circular=True)


# ---------------------------------------------------------------
# STACK (vertical, top is the last item)
# ---------------------------------------------------------------
def draw_stack(items, title="Stack"):
    if not items:
        print("Stack is empty - nothing to draw.")
        return

    w, h = 3.2, 1.0
    fig, ax = _new_axes(5.5, max(4, len(items) * 1.1 + 2), title)

    for i, song in enumerate(items):  # i = 0 is the bottom
        _box(ax, 0, i * h, w, h * 0.9, _song_label(song, 20).replace("\n", " - "))

    top_y = (len(items) - 1) * h + h * 0.45
    ax.annotate("TOP\n(push / pop / peek)", xy=(w, top_y), xytext=(w + 1.6, top_y),
                va="center", fontsize=10, fontweight="bold", color=START_EDGE,
                arrowprops=dict(arrowstyle="->", color=START_EDGE, lw=2))
    ax.text(w / 2, -0.5, "BOTTOM", ha="center", fontsize=10, color="gray")

    ax.set_xlim(-0.5, w + 3.8)
    ax.set_ylim(-1, len(items) * h + 0.8)
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------
# QUEUE (horizontal, front on the left)
# ---------------------------------------------------------------
def draw_queue(items, title="Queue"):
    if not items:
        print("Queue is empty - nothing to draw.")
        return

    w, h, gap = 2.0, 1.1, 0.25
    n = len(items)
    fig, ax = _new_axes(max(8, n * 2.3), 4, title)

    for i, song in enumerate(items):
        _box(ax, i * (w + gap), 0, w, h, _song_label(song))

    last_right = (n - 1) * (w + gap) + w

    # dequeue arrow (out the front)
    ax.annotate("DEQUEUE\n(front)", xy=(-0.1, h / 2), xytext=(-1.8, h / 2),
                ha="center", va="center", fontsize=10, fontweight="bold",
                color=HIGHLIGHT,
                arrowprops=dict(arrowstyle="<-", color=HIGHLIGHT, lw=2))
    # enqueue arrow (in the rear)
    ax.annotate("ENQUEUE\n(rear)", xy=(last_right + 0.1, h / 2),
                xytext=(last_right + 1.9, h / 2),
                ha="center", va="center", fontsize=10, fontweight="bold",
                color=START_EDGE,
                arrowprops=dict(arrowstyle="->", color=START_EDGE, lw=2))

    ax.set_xlim(-3.2, last_right + 3.2)
    ax.set_ylim(-1, h + 1)
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------
# TREES (binary tree + BST share one drawing routine)
# ---------------------------------------------------------------
def _tree_positions(root):
    """x = in-order index, y = -depth."""
    pos, counter = {}, [0]

    def walk(node, depth):
        if node is None:
            return
        walk(node.left, depth + 1)
        pos[node] = (counter[0], -depth)
        counter[0] += 1
        walk(node.right, depth + 1)

    walk(root, 0)
    return pos


def _draw_tree(root, label_fn, title, order_fn=None, subtitle=None):
    if root is None:
        print("Tree is empty - nothing to draw.")
        return

    pos = _tree_positions(root)
    n = len(pos)
    depth = max(-y for _, y in pos.values()) + 1

    fig, ax = _new_axes(max(8, n * 1.1), max(4.5, depth * 1.6), title)
    if subtitle:
        ax.set_title(f"{title}\n{subtitle}", fontsize=14, fontweight="bold")

    # edges first (so circles sit on top)
    for node, (x, y) in pos.items():
        for child in (node.left, node.right):
            if child is not None:
                cx, cy = pos[child]
                ax.plot([x, cx], [y, cy], color=ARROW, lw=1.8, zorder=1)

    r = 0.38
    for node, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), r, facecolor=NODE_FILL, edgecolor=NODE_EDGE,
                            linewidth=2, zorder=2))
        ax.text(x, y, label_fn(node), ha="center", va="center", fontsize=9,
                fontweight="bold", zorder=3)

        if order_fn is not None:
            num = order_fn(node)
            if num is not None:
                ax.add_patch(Circle((x - r * 0.9, y + r * 0.9), 0.17,
                                    facecolor=HIGHLIGHT, edgecolor="white",
                                    zorder=4))
                ax.text(x - r * 0.9, y + r * 0.9, str(num), ha="center",
                        va="center", fontsize=8, color="white",
                        fontweight="bold", zorder=5)

    ax.set_xlim(-1, n)
    ax.set_ylim(-depth + 0.2, 1)
    ax.set_aspect("equal")
    plt.tight_layout()
    plt.show()


def draw_binary_tree(root, title="Binary Tree"):
    """Generic binary tree whose nodes have .data/.left/.right."""
    _draw_tree(root, lambda node: str(node.data), title)


def draw_tree_traversal(root, traversal, name="Traversal"):
    """
    traversal = list of node.data values in visit order
    (e.g. what tree.preorder(tree.root) returns).
    Red badges show the visit order.
    """
    order = {value: i for i, value in enumerate(traversal, start=1)}
    _draw_tree(
        root,
        lambda node: str(node.data),
        f"{name} Traversal",
        order_fn=lambda node: order.get(node.data),
        subtitle="Red numbers show visit order",
    )


def draw_bst(root, title="Binary Search Tree"):
    """BST whose nodes have .song (with .song_id)/.left/.right."""
    _draw_tree(root, lambda node: str(node.song.song_id), title)


# ---------------------------------------------------------------
# GRAPHS
# ---------------------------------------------------------------
def _circle_layout(graph):
    nodes = list(graph.keys())
    n = len(nodes)
    return {
        node: (math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n))
        for i, node in enumerate(nodes)
    }


def _bfs_tree(graph, start):
    """Same visiting order as bfs.py, but also returns the discovery edges."""
    visited, order, edges = {start}, [], []
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        order.append(cur)
        for nb in graph[cur]:
            if nb not in visited:
                visited.add(nb)
                edges.append((cur, nb))
                queue.append(nb)
    return order, edges


def _dfs_tree(graph, start):
    """Same visiting order as dfs.py, but also returns the discovery edges."""
    visited, order, edges = set(), [], []

    def walk(node, parent):
        visited.add(node)
        order.append(node)
        if parent is not None:
            edges.append((parent, node))
        for nb in graph[node]:
            if nb not in visited:
                walk(nb, node)

    walk(start, None)
    return order, edges


def _draw_graph(graph, title, order=None, tree_edges=None, start=None, subtitle=None):
    if not graph:
        print("Graph is empty - nothing to draw.")
        return

    pos = _circle_layout(graph)
    fig, ax = _new_axes(8, 7, title)
    if subtitle:
        ax.set_title(f"{title}\n{subtitle}", fontsize=14, fontweight="bold")

    # all edges (grey)
    drawn = set()
    for a in graph:
        for b in graph[a]:
            key = frozenset((a, b))
            if key in drawn:
                continue
            drawn.add(key)
            (x1, y1), (x2, y2) = pos[a], pos[b]
            ax.plot([x1, x2], [y1, y2], color="#9ca3af", lw=1.8, zorder=1)

    # traversal edges (red arrows) on top
    r = 0.12
    for a, b in (tree_edges or []):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        d = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        _arrow(ax, (x1 + ux * r, y1 + uy * r), (x2 - ux * r, y2 - uy * r),
               color=HIGHLIGHT, lw=2.5)

    # nodes
    order_idx = {node: i for i, node in enumerate(order or [], start=1)}
    for node, (x, y) in pos.items():
        is_start = node == start
        ax.add_patch(Circle((x, y), r, facecolor=NODE_FILL,
                            edgecolor=START_EDGE if is_start else NODE_EDGE,
                            linewidth=3.5 if is_start else 2, zorder=3))
        ax.text(x, y, str(node), ha="center", va="center", fontsize=10,
                fontweight="bold", zorder=4)
        if node in order_idx:
            bx, by = x + r * 0.9, y + r * 0.9
            ax.add_patch(Circle((bx, by), 0.05, facecolor=HIGHLIGHT,
                                edgecolor="white", zorder=5))
            ax.text(bx, by, str(order_idx[node]), ha="center", va="center",
                    fontsize=8, color="white", fontweight="bold", zorder=6)

    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    plt.tight_layout()
    plt.show()


def draw_graph(graph, title="Graph", start=None):
    """Plain graph. The start node (if given) gets a green outline."""
    _draw_graph(graph, title, start=start)


def draw_bfs(graph, order, start):
    """
    `order` can be the list returned by bfs(); if it is None we recompute it,
    so this works even if bfs() only prints.
    """
    if start not in graph:
        print("Start node not found.")
        return
    computed_order, edges = _bfs_tree(graph, start)
    _draw_graph(graph, "BFS Traversal", order=order or computed_order,
                tree_edges=edges, start=start,
                subtitle="Red numbers = visit order, red arrows = discovery path")


def draw_dfs(graph, order, start):
    """Same idea as draw_bfs, for DFS."""
    if start not in graph:
        print("Start node not found.")
        return
    computed_order, edges = _dfs_tree(graph, start)
    _draw_graph(graph, "DFS Traversal", order=order or computed_order,
                tree_edges=edges, start=start,
                subtitle="Red numbers = visit order, red arrows = discovery path")
    


    # ===============================================================
#                          PHASE 3
# ===============================================================

WHITE = "#ffffff"
GREY = "#d1d5db"
YELLOW = "#fde68a"
GREEN = "#86efac"
BLUE = "#bfdbfe"
ORANGE = "#fdba74"
RED = "#fca5a5"


# ---------------------------------------------------------------
# Phase 3 helpers
# ---------------------------------------------------------------
def _cell_text(song, attribute):
    """Text inside an array cell: just the id, or 'id' over 'attribute value'."""
    if attribute == "song_id":
        return str(song.song_id)
    return f"{song.song_id}\n{getattr(song, attribute)}"


def _draw_cells(ax, texts, y, colors, x0=0.0, height=0.9, fontsize=9):
    """Draw one array as a row of boxes. Cell i sits at x = x0 + i."""
    for i, (text, color) in enumerate(zip(texts, colors)):
        ax.add_patch(Rectangle((x0 + i, y), 0.92, height, facecolor=color,
                               edgecolor="#374151", linewidth=1.5))
        ax.text(x0 + i + 0.46, y + height / 2, text, ha="center", va="center",
                fontsize=fontsize)


def _legend(ax, items):
    """items = [(label, colour), ...] drawn under the diagram."""
    handles = [Patch(facecolor=c, edgecolor="#374151", label=l) for l, c in items]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.0),
              ncol=len(items), frameon=False, fontsize=9)


# ---------------------------------------------------------------
# LINEAR SEARCH
# ---------------------------------------------------------------
def draw_linear_search(songs, target_id, checked, found_index):
    """One row per step. Yellow = being checked, grey = already checked."""
    n = len(songs)
    rows = len(checked)
    gap = 1.3

    fig, ax = _new_axes(max(9, n * 0.9 + 3), rows * 0.75 + 3,
                        f"Linear Search - looking for song_id {target_id}")

    ids = [str(s.song_id) for s in songs]

    for r, current in enumerate(checked):
        y = -r * gap
        is_last = r == rows - 1

        colors = []
        for i in range(n):
            if i == current:
                colors.append(GREEN if (is_last and found_index == current) else YELLOW)
            elif i < current:
                colors.append(GREY)
            else:
                colors.append(WHITE)

        _draw_cells(ax, ids, y, colors)

        # arrow pointing at the element being checked
        ax.annotate("", xy=(current + 0.46, y + 0.92), xytext=(current + 0.46, y + 1.25),
                    arrowprops=dict(arrowstyle="->", color=HIGHLIGHT, lw=2))

        ax.text(-0.3, y + 0.45, f"Step {r + 1}", ha="right", va="center", fontsize=10)

        songs_id = songs[current].song_id
        if is_last and found_index == current:
            note = f"{songs_id} == {target_id}  FOUND"
        else:
            note = f"{songs_id} != {target_id}"
        ax.text(n + 0.2, y + 0.45, note, ha="left", va="center", fontsize=10)

    # index numbers under the last row
    y_last = -(rows - 1) * gap
    for i in range(n):
        ax.text(i + 0.46, y_last - 0.3, str(i), ha="center", va="center",
                fontsize=8, color="gray")
    ax.text(-0.3, y_last - 0.3, "index", ha="right", va="center", fontsize=8, color="gray")

    if found_index == -1:
        ax.text(n / 2, y_last - 0.9, f"song_id {target_id} is NOT in the list "
                f"(all {n} songs checked)", ha="center", fontsize=11, color=HIGHLIGHT)

    _legend(ax, [("being checked", YELLOW), ("already checked", GREY),
                 ("found", GREEN), ("not checked yet", WHITE)])

    ax.set_xlim(-2.5, n + 5.5)
    ax.set_ylim(y_last - 1.4, 1.6)
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------
# BINARY SEARCH
# ---------------------------------------------------------------
def draw_binary_search(songs, target_id, steps, found_index, title="Binary Search"):
    """One row per round, showing low (L), mid (M) and high (H)."""
    n = len(songs)
    rows = len(steps)
    gap = 1.9

    fig, ax = _new_axes(max(9, n * 0.9 + 3), rows * 0.95 + 3.2,
                        f"{title}\nLooking for song_id {target_id}")

    ids = [str(s.song_id) for s in songs]

    for r, (low, mid, high) in enumerate(steps):
        y = -r * gap
        is_last = r == rows - 1
        matched = is_last and found_index == mid

        colors = []
        for i in range(n):
            if i == mid:
                colors.append(GREEN if matched else YELLOW)
            elif low <= i <= high:
                colors.append(BLUE)
            else:
                colors.append(GREY)

        _draw_cells(ax, ids, y, colors)

        # L / M / H labels under the cells
        tags = {}
        for tag, idx in (("L", low), ("M", mid), ("H", high)):
            tags.setdefault(idx, []).append(tag)
        for idx, tag_list in tags.items():
            ax.text(idx + 0.46, y - 0.3, ",".join(tag_list), ha="center", va="center",
                    fontsize=10, fontweight="bold", color=HIGHLIGHT)

        ax.text(-0.3, y + 0.45, f"Step {r + 1}", ha="right", va="center", fontsize=10)

        mid_id = songs[mid].song_id
        if mid_id == target_id:
            note = f"mid = {mid_id} == {target_id}  FOUND"
        elif target_id < mid_id:
            note = f"mid = {mid_id}, {target_id} is smaller -> go LEFT"
        else:
            note = f"mid = {mid_id}, {target_id} is larger -> go RIGHT"
        ax.text(n + 0.2, y + 0.45, note, ha="left", va="center", fontsize=10)

    y_last = -(rows - 1) * gap
    for i in range(n):
        ax.text(i + 0.46, y_last - 0.75, str(i), ha="center", va="center",
                fontsize=8, color="gray")
    ax.text(-0.3, y_last - 0.75, "index", ha="right", va="center", fontsize=8, color="gray")

    if found_index == -1:
        ax.text(n / 2, y_last - 1.4, f"low > high -> song_id {target_id} NOT found",
                ha="center", fontsize=11, color=HIGHLIGHT)

    _legend(ax, [("search range", BLUE), ("mid (checked)", YELLOW),
                 ("found", GREEN), ("thrown away", GREY)])

    ax.set_xlim(-2.5, n + 8)
    ax.set_ylim(y_last - 2.0, 1.2)
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------
# MERGE SORT  (hour-glass: divide going down, merge going down)
# ---------------------------------------------------------------
def draw_merge_sort(tree, attribute="song_id", title="Merge Sort"):
    n = tree["hi"]

    def max_depth(node):
        if node["left"] is None:
            return node["depth"]
        return max(max_depth(node["left"]), max_depth(node["right"]))

    D = max_depth(tree)
    row_h = 1.5
    h = 0.95

    fig, ax = _new_axes(max(11, n * 1.0), (2 * D + 1) * 1.0 + 3, title)

    def divide_y(depth):
        return -depth * row_h

    def merge_y(depth):
        return -(2 * D - depth) * row_h

    def draw_piece(songs, lo, y, color):
        texts = [_cell_text(s, attribute) for s in songs]
        _draw_cells(ax, texts, y, [color] * len(songs), x0=lo, height=h, fontsize=8)

    def centre(node):
        return (node["lo"] + node["hi"]) / 2 - 0.04

    def walk(node):
        d = node["depth"]
        is_leaf = node["left"] is None

        # DIVIDE box (before sorting)
        draw_piece(node["before"], node["lo"], divide_y(d), BLUE)

        if is_leaf:
            if d != D:
                # leaf above the bottom row: its "merge" copy is drawn lower down
                draw_piece(node["after"], node["lo"], merge_y(d), GREEN)
                _arrow(ax, (centre(node), divide_y(d)), (centre(node), merge_y(d) + h),
                       color="#9ca3af", lw=1.2)
            return

        # MERGE box (after sorting)
        draw_piece(node["after"], node["lo"], merge_y(d), GREEN)

        for child in (node["left"], node["right"]):
            # divide arrow: parent -> child
            _arrow(ax, (centre(node), divide_y(d)),
                   (centre(child), divide_y(d + 1) + h), color=ARROW)
            # merge arrow: child's result -> parent's result
            child_result_y = divide_y(child["depth"]) if (child["left"] is None and child["depth"] == D) \
                else merge_y(child["depth"])
            _arrow(ax, (centre(child), child_result_y),
                   (centre(node), merge_y(d) + h), color=HIGHLIGHT)
            walk(child)

    walk(tree)

    ax.text(-0.5, divide_y(0) + h / 2, "DIVIDE\n(split in half)", ha="right",
            va="center", fontsize=10, fontweight="bold", color=BOX_EDGE)
    ax.text(-0.5, merge_y(0) + h / 2, "MERGE\n(combine in order)", ha="right",
            va="center", fontsize=10, fontweight="bold", color="#15803d")

    _legend(ax, [("before sorting (divide)", BLUE), ("sorted piece (merge)", GREEN)])

    ax.set_xlim(-3.5, n + 0.5)
    ax.set_ylim(merge_y(0) - 1.0, 1.5)
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------
# QUICK SORT
# ---------------------------------------------------------------
def draw_quick_sort(original, steps, sorted_songs, attribute="rating", title="Quick Sort"):
    """
    Row 0   : the starting list
    Row 1.. : the list after each partition
              red = pivot, blue = <= pivot, orange = > pivot,
              green = already in its final place, grey = not in this range
    """
    n = len(original)
    rows = len(steps) + 2
    gap = 1.5

    fig, ax = _new_axes(max(10, n * 0.95 + 4), rows * 0.85 + 3.2, title)

    # starting row
    _draw_cells(ax, [_cell_text(s, attribute) for s in original], 0, [WHITE] * n, fontsize=8)
    ax.text(-0.3, 0.45, "Start", ha="right", va="center", fontsize=10)

    for r, step in enumerate(steps, start=1):
        y = -r * gap
        low, high, p = step["low"], step["high"], step["pivot_index"]

        colors = []
        for i in range(n):
            if low <= i <= high:
                if i == p:
                    colors.append(RED)
                elif i < p:
                    colors.append(BLUE)
                else:
                    colors.append(ORANGE)
            elif i in step["fixed"]:
                colors.append(GREEN)
            else:
                colors.append(GREY)

        _draw_cells(ax, [_cell_text(s, attribute) for s in step["array"]], y, colors, fontsize=8)

        ax.text(-0.3, y + 0.45, f"Step {r}", ha="right", va="center", fontsize=10)
        ax.text(n + 0.2, y + 0.45,
                f"pivot = {step['pivot_value']}   range [{low}..{high}]",
                ha="left", va="center", fontsize=9)
        ax.annotate("pivot", xy=(p + 0.46, y + 0.95), xytext=(p + 0.46, y + 1.3),
                    ha="center", fontsize=8, color=HIGHLIGHT,
                    arrowprops=dict(arrowstyle="->", color=HIGHLIGHT, lw=1.5))

    # final row
    y = -(len(steps) + 1) * gap
    _draw_cells(ax, [_cell_text(s, attribute) for s in sorted_songs], y, [GREEN] * n, fontsize=8)
    ax.text(-0.3, y + 0.45, "Sorted", ha="right", va="center", fontsize=10, fontweight="bold")

    _legend(ax, [("pivot", RED), ("<= pivot", BLUE), ("> pivot", ORANGE),
                 ("final position", GREEN), ("not in this range", GREY)])

    ax.set_xlim(-2.5, n + 6.5)
    ax.set_ylim(y - 1.3, 1.9)
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------
# HEAP  (tree view + array view)
# ---------------------------------------------------------------
def draw_heap(items, title="Max Heap", highlight=None):
    """
    items     = heap.items (the list stored inside the heap)
    highlight = optional set of indices to colour orange
    """
    if not items:
        print("Heap is empty - nothing to draw.")
        return

    highlight = highlight or set()
    n = len(items)
    levels = int(math.log2(n)) + 1
    slot = 1.7                                  # width of one bottom-level slot
    width = (2 ** (levels - 1)) * slot
    level_h = 1.7

    fig, ax = _new_axes(max(9, width * 0.75), levels * 1.5 + 3.5, title)

    # positions: level L has 2^L nodes spread evenly across the width
    pos = {}
    for i in range(n):
        level = int(math.log2(i + 1))
        k = i - (2 ** level - 1)
        x = (k + 0.5) / (2 ** level) * width
        pos[i] = (x, -level * level_h)

    # parent -> child lines
    for i in range(1, n):
        parent = (i - 1) // 2
        ax.plot([pos[parent][0], pos[i][0]], [pos[parent][1], pos[i][1]],
                color=ARROW, lw=1.8, zorder=1)

    # nodes
    r = 0.55
    for i, song in enumerate(items):
        x, y = pos[i]
        fill = ORANGE if i in highlight else (GREEN if i == 0 else NODE_FILL)
        ax.add_patch(Circle((x, y), r, facecolor=fill, edgecolor=NODE_EDGE,
                            linewidth=2, zorder=2))
        ax.text(x, y, f"{song.song_id}\n{song.rating}", ha="center", va="center",
                fontsize=8, fontweight="bold", zorder=3)
        ax.text(x + r + 0.05, y + r * 0.8, f"[{i}]", ha="left", va="center",
                fontsize=7, color="gray", zorder=3)

    ax.text(pos[0][0] - r - 0.2, pos[0][1], "MAX\n(root)", ha="right", va="center",
            fontsize=9, fontweight="bold", color="#15803d")

    # array view under the tree
    array_y = -levels * level_h - 0.2
    x0 = width / 2 - n / 2
    colors = [ORANGE if i in highlight else (GREEN if i == 0 else NODE_FILL) for i in range(n)]
    _draw_cells(ax, [f"{s.song_id}\n{s.rating}" for s in items], array_y, colors,
                x0=x0, height=0.95, fontsize=8)
    for i in range(n):
        ax.text(x0 + i + 0.46, array_y - 0.3, str(i), ha="center", va="center",
                fontsize=8, color="gray")
    ax.text(width / 2, array_y + 1.35, "Array representation   (each cell = song_id over rating)",
            ha="center", fontsize=9)

    ax.text(width / 2, array_y - 0.85,
            "parent(i) = (i-1)//2     left(i) = 2i+1     right(i) = 2i+2",
            ha="center", fontsize=9, color="gray")

    ax.set_xlim(-2, width + 1)
    ax.set_ylim(array_y - 1.3, 1.2)
    ax.set_aspect("equal")
    plt.tight_layout()
    plt.show()


# ---------------------------------------------------------------
# PRIORITY QUEUE
# ---------------------------------------------------------------
def draw_priority_queue(songs_in_order, title="Priority Queue"):
    """
    songs_in_order = songs with the HIGHEST priority first
    (use PriorityQueue.in_priority_order()).
    Darker box = higher rating = served earlier.
    """
    if not songs_in_order:
        print("Priority queue is empty - nothing to draw.")
        return

    n = len(songs_in_order)
    w, h, gap = 1.9, 1.7, 0.3

    fig, ax = _new_axes(max(9, n * 1.5 + 5), 4.6, title)

    ratings = [s.rating for s in songs_in_order]
    lo, hi = min(ratings), max(ratings)
    cmap = plt.cm.Blues

    for i, song in enumerate(songs_in_order):
        x = i * (w + gap)
        shade = 0.25 + 0.5 * ((song.rating - lo) / (hi - lo) if hi > lo else 1.0)

        ax.add_patch(FancyBboxPatch((x, 0), w, h, boxstyle="round,pad=0.02,rounding_size=0.1",
                                    facecolor=cmap(shade), edgecolor=BOX_EDGE, linewidth=2))

        title_text = str(getattr(song, "title", ""))
        if len(title_text) > 14:
            title_text = title_text[:13] + "…"

        ax.text(x + w / 2, h * 0.76, f"{song.rating}", ha="center", va="center",
                fontsize=13, fontweight="bold")
        ax.text(x + w / 2, h * 0.46, f"id {song.song_id}", ha="center", va="center", fontsize=9)
        ax.text(x + w / 2, h * 0.2, title_text, ha="center", va="center", fontsize=7)

        ax.text(x + w / 2, h + 0.3, f"#{i + 1}", ha="center", va="center",
                fontsize=10, color="gray")

    last_right = (n - 1) * (w + gap) + w

    ax.annotate("DEQUEUE\n(highest\nrating leaves\nfirst)", xy=(-0.1, h / 2),
                xytext=(-2.0, h / 2), ha="center", va="center", fontsize=9,
                fontweight="bold", color=HIGHLIGHT,
                arrowprops=dict(arrowstyle="<-", color=HIGHLIGHT, lw=2))
    ax.annotate("ENQUEUE\n(placed by\nrating, not\narrival)", xy=(last_right + 0.1, h / 2),
                xytext=(last_right + 2.0, h / 2), ha="center", va="center", fontsize=9,
                fontweight="bold", color=START_EDGE,
                arrowprops=dict(arrowstyle="->", color=START_EDGE, lw=2))

    ax.text(0 + w / 2, -0.45, "FRONT", ha="center", fontsize=9, fontweight="bold")
    ax.text(last_right - w / 2, -0.45, "REAR", ha="center", fontsize=9, fontweight="bold")
    ax.text((last_right) / 2, -1.0, "Priority = song rating   (higher rating = higher priority)",
            ha="center", fontsize=10, color="gray")

    ax.set_xlim(-3.5, last_right + 3.5)
    ax.set_ylim(-1.5, h + 0.9)
    plt.tight_layout()
    plt.show()
"""
visualizer_phase4.py
Matplotlib diagrams for Phase 4 (Greedy, Dynamic Programming, Backtracking).

This is a SEPARATE file on purpose: your existing visualizer.py is not
touched.  It does not import anything from visualizer.py either, so a
change in one file can never break the other.

Functions:
    draw_greedy(result, title)
    draw_knapsack(result, title)
    draw_backtracking(result, title)
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Patch

# ---------------------------------------------------------------
# colours / small helpers
# ---------------------------------------------------------------
GREEN = "#86efac"
RED = "#fca5a5"
GREY = "#d1d5db"
BLUE = "#bfdbfe"
EDGE = "#374151"
GENRE_COLOURS = ["#93c5fd", "#fda4af", "#86efac", "#fcd34d", "#c4b5fd", "#67e8f9"]


def _mmss(seconds):
    return f"{int(seconds) // 60}:{int(seconds) % 60:02d}"


def _genre_colours(songs):
    names = []
    for song in songs:
        if song.genre not in names:
            names.append(song.genre)
    return {name: GENRE_COLOURS[i % len(GENRE_COLOURS)] for i, name in enumerate(names)}


def _draw_timeline(ax, chosen, budget, title, colours=None):
    """A bar from 0 to the time limit, filled with the chosen songs."""
    colours = colours or _genre_colours(chosen)
    x = 0
    for song in chosen:
        ax.add_patch(Rectangle((x, 0), song.duration, 1, facecolor=colours[song.genre],
                               edgecolor=EDGE, linewidth=1.5))
        if song.duration > budget * 0.045:
            ax.text(x + song.duration / 2, 0.62, str(song.song_id), ha="center",
                    va="center", fontsize=9, fontweight="bold")
            ax.text(x + song.duration / 2, 0.3, _mmss(song.duration), ha="center",
                    va="center", fontsize=7)
        x += song.duration

    if x < budget:
        ax.add_patch(Rectangle((x, 0), budget - x, 1, facecolor="white", edgecolor="#9ca3af",
                               hatch="//", linewidth=1))
        if budget - x > budget * 0.05:                      # only label if there is room
            ax.text(x + (budget - x) / 2, 0.5, f"unused\n{_mmss(budget - x)}", ha="center",
                    va="center", fontsize=8, color="#6b7280")

    ax.axvline(budget, color="#dc2626", linewidth=2)
    ax.text(budget, 1.12, f"limit {_mmss(budget)}", ha="right", fontsize=9, color="#dc2626")

    step = 300 if budget >= 900 else 60
    ticks = list(range(0, int(budget) + 1, step))
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t // 60}m" for t in ticks], fontsize=8)
    ax.set_xlim(0, budget * 1.02)
    ax.set_ylim(-0.1, 1.35)
    ax.set_yticks([])
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.set_title(title, fontsize=11, fontweight="bold", loc="left")

    handles = [Patch(facecolor=c, edgecolor=EDGE, label=g) for g, c in colours.items()]
    if handles:                                            # nothing to show if no songs at all
        ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.35),
                  ncol=len(handles), frameon=False, fontsize=8)


# ---------------------------------------------------------------
# GREEDY
# ---------------------------------------------------------------
def draw_greedy(result, title="Greedy Algorithm - most songs in the time limit"):
    ordered = result["ordered"]
    steps = result["steps"]
    chosen = result["songs"]
    budget = result["budget"]
    used = result.get("used", sum(s.duration for s in chosen))
    unused = result.get("unused", budget - used)

    shown = min(len(ordered), 26)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(max(12, shown * 0.65), 7.8),
                                   gridspec_kw={"height_ratios": [1.4, 1]})
    fig.suptitle(title, fontsize=14, fontweight="bold")

    # ---- top: the order the greedy rule looked at the songs ----
    ax1.set_title("Candidate Songs: sorted shortest first (tie-break: higher rating first). "
                  "Greedy selection picks shortest tracks until limit is reached.", fontsize=9.5, loc="left")
    for i in range(shown):
        song = ordered[i]
        if i < len(steps):
            is_take = (steps[i][1] == "take")
            colour = GREEN if is_take else RED
            word = "TAKE" if is_take else "SKIP"
            text_color = "#166534" if is_take else "#991b1b"
        else:
            colour = GREY
            word = ""
            text_color = "gray"

        ax1.add_patch(Rectangle((i, 0), 0.92, 1.0, facecolor=colour, edgecolor=EDGE, linewidth=1.5))
        ax1.text(i + 0.46, 0.66, str(song.song_id), ha="center", va="center", fontsize=8.5,
                 fontweight="bold")
        ax1.text(i + 0.46, 0.32, f"{song.duration}s", ha="center", va="center", fontsize=8)
        ax1.text(i + 0.46, -0.22, f"#{i + 1}", ha="center", va="center", fontsize=7.5, color="gray")
        if word:
            ax1.text(i + 0.46, 1.20, word, ha="center", va="center", fontsize=7,
                     color=text_color, fontweight="bold")

    ax1.set_xlim(-0.2, shown)
    ax1.set_ylim(-0.5, 1.45)
    ax1.axis("off")
    ax1.legend(handles=[Patch(facecolor=GREEN, edgecolor=EDGE, label=f"Selected / Taken ({len(chosen)})"),
                        Patch(facecolor=RED, edgecolor=EDGE, label=f"Skipped / Exceeds Limit ({len(ordered) - len(chosen)})"),
                        Patch(facecolor=GREY, edgecolor=EDGE, label="Unprocessed Candidates")],
               loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3, frameon=False, fontsize=9)

    # ---- bottom: how the time limit gets filled ----
    total_rating = round(sum(s.rating for s in chosen), 1)
    _draw_timeline(ax2, chosen, budget,
                   f"Result: {len(chosen)} songs (max count) | Used: {_mmss(used)} ({used}s) of {_mmss(budget)} ({budget}s) limit | "
                   f"Unused: {_mmss(unused)} ({unused}s) | Total Rating: {total_rating}",
                   colours=_genre_colours(ordered))
    fig.subplots_adjust(top=0.89, bottom=0.13, hspace=0.55, left=0.04, right=0.98)
    plt.show()


# ---------------------------------------------------------------
# DYNAMIC PROGRAMMING (0/1 knapsack)
# ---------------------------------------------------------------
def draw_knapsack(result, title="Dynamic Programming - 0/1 Knapsack (best total rating)"):
    import numpy as np

    table = np.array(result["table"], dtype=float) / 10.0       # back to rating units
    songs_all = result["songs_all"]
    chosen = result["songs"]
    budget = result["budget"]
    chosen_ids = {s.song_id for s in chosen}

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(13, 9),
                                   gridspec_kw={"height_ratios": [2.4, 1]})
    fig.suptitle(title, fontsize=14, fontweight="bold")

    # ---- top: the DP table as a heat-map ----
    image = ax1.imshow(table, aspect="auto", cmap="Blues", interpolation="nearest")
    ax1.set_title("DP table:  cell (row i, column t) = best total rating using the first i songs "
                  "within t seconds.   Red line = the trace-back that finds the chosen songs.",
                  fontsize=9, loc="left")
    ax1.set_yticks(range(len(songs_all) + 1))
    labels = ["no songs"] + [str(s.song_id) for s in songs_all]
    ax1.set_yticklabels(labels, fontsize=7)
    for tick, label in zip(ax1.get_yticklabels(), labels):
        if label.isdigit() and int(label) in chosen_ids:
            tick.set_color("#b91c1c")
            tick.set_fontweight("bold")
    step = 300 if budget >= 900 else 60
    ticks = list(range(0, budget + 1, step))
    ax1.set_xticks(ticks)
    ax1.set_xticklabels([f"{t // 60}m" for t in ticks], fontsize=8)
    ax1.set_xlabel("time available (t)")
    ax1.set_ylabel("song considered (i)   [red = taken]")
    path = result["path"]
    ax1.plot([c for _, c in path], [i for i, _ in path], color="#dc2626", linewidth=1.8,
             marker="o", markersize=3)
    ax1.plot([budget], [len(songs_all)], marker="*", color="#f59e0b", markersize=14,
             markeredgecolor="black")
    ax1.annotate("answer", xy=(budget, len(songs_all)), xytext=(budget * 0.88, len(songs_all) - 4),
                 fontsize=9, color="#92400e", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#92400e"))
    cbar = fig.colorbar(image, ax=ax1, pad=0.01)
    cbar.set_label("best total rating", fontsize=8)

    # ---- bottom: the chosen playlist ----
    total_rating = round(sum(s.rating for s in chosen), 1)
    _draw_timeline(ax2, chosen, budget,
                   f"Result: {len(chosen)} songs, {_mmss(result['used'])} used of {_mmss(budget)}, "
                   f"total rating {total_rating}  (the maximum possible)",
                   colours=_genre_colours(songs_all))
    fig.subplots_adjust(top=0.92, bottom=0.12, hspace=0.45, left=0.07, right=0.97)
    plt.show()


# ---------------------------------------------------------------
# BACKTRACKING
# ---------------------------------------------------------------
MAX_DRAWN_NODES = 60


def draw_backtracking(result, title="Backtracking - building a playlist that obeys the rules"):
    nodes = result["nodes"]
    stats = result["stats"]
    settings = result["settings"]

    drawn = min(len(nodes), MAX_DRAWN_NODES)
    children = {i: [] for i in range(drawn)}
    for i in range(1, drawn):
        children[nodes[i]["parent"]].append(i)

    # x position: leaves get 0,1,2...  a parent sits in the middle of its children
    pos = {}
    counter = [0]

    def place(i):
        if not children[i]:
            pos[i] = (counter[0], -nodes[i]["depth"])
            counter[0] += 1
        else:
            for child in children[i]:
                place(child)
            xs = [pos[child][0] for child in children[i]]
            pos[i] = (sum(xs) / len(xs), -nodes[i]["depth"])

    place(0)
    width = max(counter[0], 6)
    depth = max(-y for _, y in pos.values()) + 1

    y_range = (depth - 1) * 1.6 + 3.1                   # same range as set_ylim below
    fig, ax = plt.subplots(figsize=(max(11, width * 0.6), max(5.5, y_range * 0.62 + 0.8)))
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.axis("off")

    for i in range(1, drawn):
        (x1, y1), (x2, y2) = pos[nodes[i]["parent"]], pos[i]
        ax.plot([x1, x2], [y1 * 1.6, y2 * 1.6], color="#6b7280", linewidth=1.3, zorder=1)

    for i in range(drawn):
        x, y = pos[i]
        y *= 1.6
        node = nodes[i]
        if node["status"] == "root":
            colour, text = BLUE, "START"
        elif node["status"] == "solution":
            colour, text = GREEN, str(node["song"].song_id)
        else:
            colour, text = RED, str(node["song"].song_id)
        ax.add_patch(Circle((x, y), 0.36, facecolor=colour, edgecolor=EDGE, linewidth=1.6, zorder=2))
        ax.text(x, y, text, ha="center", va="center", fontsize=7 if i == 0 else 8,
                fontweight="bold", zorder=3)
        if node["rejected"]:
            ax.text(x, y - 0.55, f"x{node['rejected']}", ha="center", va="center",
                    fontsize=6.5, color="#6b7280")

    ax.set_xlim(-1, width)
    ax.set_ylim(-(depth - 1) * 1.6 - 1.4, 1.0)

    # ---- summary under the tree ----
    if result["solutions"]:
        solution = result["solutions"][0]
        total = sum(s.duration for s in solution)
        summary = (f"Solution: {' -> '.join(str(s.song_id) for s in solution)}    "
                   f"total {_mmss(total)} (limit {_mmss(settings['budget'])})")
        colour = "#166534"
    elif result["hit_limit"]:
        summary = "Search stopped: the safety limit on tries was reached (no playlist found yet)."
        colour = "#b45309"
    else:
        summary = "No playlist satisfies all the rules - every possibility was tried."
        colour = "#991b1b"
    ax.text(width / 2 - 0.5, -(depth - 1) * 1.6 - 1.0, summary, ha="center", fontsize=11,
            fontweight="bold", color=colour)
    ax.text(width / 2 - 0.5, -(depth - 1) * 1.6 - 1.45,
            f"Rules: {settings['length']} songs, rating >= {settings['min_rating']}, "
            f"no artist or genre twice in a row.   "
            f"Tries: {stats['tries']}   Rejected: {stats['rejected']}   "
            f"Backtracks: {stats['backtracks']}", ha="center", fontsize=9, color="gray")
    if len(nodes) > drawn:
        ax.text(width - 0.5, 0.8, f"(showing first {drawn} of {len(nodes)} placements)",
                ha="right", fontsize=8, color="gray")

    ax.legend(handles=[Patch(facecolor=GREEN, edgecolor=EDGE, label="on the final playlist"),
                       Patch(facecolor=RED, edgecolor=EDGE, label="dead end -> backtracked"),
                       Patch(facecolor="white", edgecolor="white", label="xN = N songs rejected by the rules")],
              loc="upper left", fontsize=8, frameon=False)
    ax.set_ylim(-(depth - 1) * 1.6 - 1.9, 1.2)
    ax.set_aspect("equal")                              # keep the nodes round
    plt.tight_layout()
    plt.show()