"""
=============================================================================
  DATA STRUCTURES PROJECT  -  INTERACTIVE VISUALIZER LAUNCHER
=============================================================================
  Run this file instead of main.py.
  Pick any concept from the menu and its visualisation opens immediately.
  Close the window and you are back at the menu - no waiting, no skipping.
=============================================================================
"""

import contextlib
import io
import os
import sys


# -- helpers ------------------------------------------------------------------

def _silence(fn, *args, **kwargs):
    """Call fn(*args, **kwargs) while suppressing all stdout noise."""
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*args, **kwargs)


def _header():
    os.system("cls" if os.name == "nt" else "clear")
    print("\033[1;36m" + "=" * 62)
    print("   DATA STRUCTURES PROJECT  -  VISUAL CONCEPT LAUNCHER")
    print("=" * 62 + "\033[0m")
    print()


def _section(title):
    print(f"\033[1;33m  -- {title}\033[0m")


def _get_songs():
    from data.songs import songs
    return songs


#PHASE 1 

def show_singly_linked_list():
    from phase1.singly_linked_list import SinglyLinkedPlaylist
    from visualizer import draw_singly_linked_list
    songs = _get_songs()
    pl = SinglyLinkedPlaylist()
    for s in songs:
        pl.append(s)
    pl.prepend(songs[7])
    pl.insert(songs[8], 2)
    pl.delete(105)
    pl.pop_first()
    pl.pop_last()
    print("  [Singly Linked List] Opening visualisation ...")
    draw_singly_linked_list(pl.head)


def show_doubly_linked_list():
    from phase1.doubly_linked_list import DoublyLinkedPlaylist
    from visualizer import draw_doubly_linked_list
    songs = _get_songs()
    pl = DoublyLinkedPlaylist()
    for s in songs:
        pl.append(s)
    pl.pop_first()
    pl.pop_last()
    print("  [Doubly Linked List] Opening visualisation ...")
    draw_doubly_linked_list(pl.head)


def show_circular_linked_list():
    from phase1.circular_linked_list import CircularLinkedPlaylist
    from visualizer import draw_circular_linked_list
    songs = _get_songs()
    pl = CircularLinkedPlaylist()
    for s in songs[:6]:
        pl.append(s)
    pl.pop_first()
    print("  [Circular Linked List] Opening visualisation ...")
    draw_circular_linked_list(pl.head)


def show_circular_doubly_linked_list():
    from phase1.circular_doubly_linked_list import CircularDoublyPlaylist
    from visualizer import draw_circular_doubly_linked_list
    songs = _get_songs()
    pl = CircularDoublyPlaylist()
    for s in songs[:6]:
        pl.append(s)
    pl.pop_first()
    pl.pop_last()
    print("  [Circular Doubly Linked List] Opening visualisation ...")
    draw_circular_doubly_linked_list(pl.head)


def show_stack():
    from phase1.stack import Stack
    from visualizer import draw_stack
    songs = _get_songs()
    st = Stack()
    for i in [0, 2, 4, 6]:
        st.push(songs[i])
    st.pop()
    print("  [Stack] Opening visualisation ...")
    draw_stack(st.items, "Recently Played - Stack")


def show_queue():
    from phase1.queue import Queue
    from visualizer import draw_queue
    songs = _get_songs()
    q = Queue()
    for i in [1, 3, 5, 7]:
        q.enqueue(songs[i])
    q.dequeue()
    print("  [Queue] Opening visualisation ...")
    draw_queue(q.items, "Upcoming Songs - Queue")


# PHASE 2 

def show_binary_tree():
    from phase2.binary_tree import BinaryTree, TreeNode
    from visualizer import draw_binary_tree
    tree = BinaryTree()
    tree.root = TreeNode("Music")
    tree.root.left = TreeNode("Hip-Hop")
    tree.root.right = TreeNode("R&B")
    tree.root.left.left = TreeNode("Rap")
    tree.root.left.right = TreeNode("Trap")
    tree.root.right.left = TreeNode("Soul")
    tree.root.right.right = TreeNode("Pop")
    print("  [Binary Tree] Opening visualisation ...")
    draw_binary_tree(tree.root, "Binary Tree")


def show_tree_traversals():
    from phase2.binary_tree import BinaryTree, TreeNode
    from visualizer import draw_tree_traversal
    tree = BinaryTree()
    tree.root = TreeNode("Music")
    tree.root.left = TreeNode("Hip-Hop")
    tree.root.right = TreeNode("R&B")
    tree.root.left.left = TreeNode("Rap")
    tree.root.left.right = TreeNode("Trap")
    tree.root.right.left = TreeNode("Soul")
    tree.root.right.right = TreeNode("Pop")
    print("  [Tree Traversals] Choose traversal:")
    print("    a) Preorder    b) Inorder    c) Postorder")
    choice = input("  > ").strip().lower()
    if choice == "a":
        order = _silence(tree.preorder, tree.root)
        draw_tree_traversal(tree.root, order, "Preorder")
    elif choice == "b":
        order = _silence(tree.inorder, tree.root)
        draw_tree_traversal(tree.root, order, "Inorder")
    else:
        order = _silence(tree.postorder, tree.root)
        draw_tree_traversal(tree.root, order, "Postorder")


def show_bst():
    from phase2.bst import SongBST
    from visualizer import draw_bst
    songs = _get_songs()
    bst = SongBST()
    for s in songs:
        _silence(bst.insert, s)
    print("  [BST] Opening visualisation ...")
    draw_bst(bst.root, "Song ID Binary Search Tree")


def show_graph():
    from phase2.graph import SongGraph
    from visualizer import draw_graph
    g = SongGraph()
    for sid in [101, 102, 103, 104, 105]:
        g.add_song(sid)
    g.add_connection(101, 102)
    g.add_connection(101, 103)
    g.add_connection(102, 104)
    g.add_connection(103, 105)
    print("  [Graph] Opening visualisation ...")
    draw_graph(g.graph, "Song Relationship Graph", start=101)


def show_bfs():
    from phase2.graph import SongGraph
    from phase2.bfs import bfs
    from visualizer import draw_bfs
    g = SongGraph()
    for sid in [101, 102, 103, 104, 105]:
        g.add_song(sid)
    g.add_connection(101, 102)
    g.add_connection(101, 103)
    g.add_connection(102, 104)
    g.add_connection(103, 105)
    result = _silence(bfs, g.graph, 101)
    print("  [BFS] Opening visualisation ...")
    draw_bfs(g.graph, result, 101)


def show_dfs():
    from phase2.graph import SongGraph
    from phase2.dfs import dfs
    from visualizer import draw_dfs
    g = SongGraph()
    for sid in [101, 102, 103, 104, 105]:
        g.add_song(sid)
    g.add_connection(101, 102)
    g.add_connection(101, 103)
    g.add_connection(102, 104)
    g.add_connection(103, 105)
    result = _silence(dfs, g.graph, 101)
    print("  [DFS] Opening visualisation ...")
    draw_dfs(g.graph, result, 101)


#  PHASE 3 

def _get_phase3_songs():
    
    songs = _get_songs()
    by_id = {song.song_id: song for song in songs}
    while True:
        raw = input("Enter Phase 3 song IDs, separated by commas: ").strip()
        try:
            ids = [int(value.strip()) for value in raw.split(",") if value.strip()]
        except ValueError:
            print("Enter numeric song IDs separated by commas.")
            continue
        if not ids:
            print("Enter at least one song ID.")
            continue
        unknown = [song_id for song_id in ids if song_id not in by_id]
        if unknown:
            print("Unknown song ID(s): " + ", ".join(map(str, unknown)))
            continue
        # Preserve the order entered and avoid inserting a song twice.
        return [by_id[song_id] for song_id in dict.fromkeys(ids)]


def _get_search_target():
    while True:
        try:
            return int(input("Enter the song ID to search for: ").strip())
        except ValueError:
            print("Enter a numeric song ID.")

def show_linear_search():
    from phase3.linear_search import linear_search
    from visualizer import draw_linear_search
    songs = _get_phase3_songs()
    target = _get_search_target()
    index, checked = _silence(linear_search, songs, target)
    print("  [Linear Search] Opening visualisation ...")
    draw_linear_search(songs, target, checked, index)


def show_binary_search():
    from phase3.binary_search import binary_search
    from phase3.merge_sort import merge_sort
    from phase3.quick_sort import quick_sort
    from visualizer import draw_binary_search
    songs = _get_phase3_songs()
    target = _get_search_target()
    by_rating, _ = _silence(quick_sort, songs, "rating", verbose=False)
    by_id, _     = _silence(merge_sort, by_rating, "song_id", verbose=False)
    index, steps = _silence(binary_search, by_id, target)
    print("  [Binary Search] Opening visualisation (sorted data) ...")
    draw_binary_search(by_id, target, steps, index,
                       "Binary Search on SORTED data (correct)")


def show_merge_sort():
    from phase3.merge_sort import merge_sort
    from phase3.quick_sort import quick_sort
    from visualizer import draw_merge_sort
    songs = _get_phase3_songs()
    by_rating, _ = _silence(quick_sort, songs, "rating", verbose=False)
    _, merge_tree = merge_sort(by_rating, "song_id")
    print("  [Merge Sort] Opening visualisation ...")
    draw_merge_sort(merge_tree, "song_id",
                    "Merge Sort - sorting the playlist by song_id")


def show_quick_sort():
    from phase3.quick_sort import quick_sort
    from visualizer import draw_quick_sort
    songs = _get_phase3_songs()
    sorted_songs, steps = quick_sort(songs, "rating")
    print("  [Quick Sort] Opening visualisation ...")
    draw_quick_sort(songs, steps, sorted_songs, "rating",
                    "Quick Sort - sorting the playlist by rating")


def show_heap():
    from phase3.heap import MaxHeap
    from visualizer import draw_heap
    songs = _get_songs()
    heap = MaxHeap(verbose=False)
    for s in songs:
        _silence(heap.insert, s)
    print("  [Max Heap] Choose state:")
    print(f"    a) After {len(songs)} insertions    b) After up to 2 extract_max operations")
    choice = input("  > ").strip().lower()
    if choice == "b":
        for _ in range(min(2, len(songs))):
            _silence(heap.extract_max)
        draw_heap(heap.items, "Max Heap - after 2 extract_max operations")
    else:
        draw_heap(heap.items, f"Max Heap - after {len(songs)} insertions (root = highest rating)")


def show_priority_queue():
    from phase3.priority_queue import PriorityQueue
    from visualizer import draw_priority_queue
    songs = _get_phase3_songs()
    pq = PriorityQueue()
    pq.heap.verbose = False
    arrival = songs
    for s in arrival:
        _silence(pq.enqueue, s)
    print("  [Priority Queue] Choose state:")
    print(f"    a) After {len(arrival)} enqueues    b) After up to 2 dequeues")
    choice = input("  > ").strip().lower()
    if choice == "b":
        for _ in range(min(2, len(arrival))):
            _silence(pq.dequeue)
        draw_priority_queue(pq.in_priority_order(),
                            "Priority Queue - after 2 dequeues")
    else:
        draw_priority_queue(pq.in_priority_order(),
                            f"Priority Queue - after {len(arrival)} enqueues")


def show_analytics_dashboard():
    from dashboard import compute_analytical_insights, plot_analytics_dashboard
    print("  [Analytics Dashboard] Computing insights ...")
    data = _silence(compute_analytical_insights)
    plot_analytics_dashboard(data)


# MENU DEFINITION 

MENU = [
    
    # Phase 1
    ("Phase 1 - Singly Linked List",       show_singly_linked_list),
    ("Phase 1 - Doubly Linked List",       show_doubly_linked_list),
    ("Phase 1 - Circular Linked List",     show_circular_linked_list),
    ("Phase 1 - Circular Doubly LL",       show_circular_doubly_linked_list),
    ("Phase 1 - Stack (Recently Played)",  show_stack),
    ("Phase 1 - Queue (Upcoming Songs)",   show_queue),
    # Phase 2
    ("Phase 2 - Binary Tree",              show_binary_tree),
    ("Phase 2 - Tree Traversals",          show_tree_traversals),
    ("Phase 2 - Binary Search Tree",       show_bst),
    ("Phase 2 - Graph",                    show_graph),
    ("Phase 2 - BFS",                      show_bfs),
    ("Phase 2 - DFS",                      show_dfs),
    # Phase 3
    ("Phase 3 - Linear Search",            show_linear_search),
    ("Phase 3 - Binary Search",            show_binary_search),
    ("Phase 3 - Merge Sort",               show_merge_sort),
    ("Phase 3 - Quick Sort",               show_quick_sort),
    ("Phase 3 - Max Heap",                 show_heap),
    ("Phase 3 - Priority Queue",           show_priority_queue),
    # Dashboard
    ("Analytics Dashboard (all insights)", show_analytics_dashboard),
]


#  MAIN LOOP 

def _print_menu():
    _header()
    current_phase = ""
    for i, (label, _) in enumerate(MENU, start=1):
        phase_prefix = label.split("-")[0].strip()
        if phase_prefix != current_phase:
            if current_phase:
                print()
            _section(phase_prefix)
            current_phase = phase_prefix
        concept = label.split("-", 1)[-1].strip()
        print(f"    \033[1;37m{i:>2}\033[0m.  {concept}")
    print()
    print("     \033[90m 0.  Exit\033[0m")
    print()


def main():
    while True:
        _print_menu()
        try:
            raw = input("  Pick a number: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  Bye!\n")
            sys.exit(0)

        if raw == "0":
            print("\n  Bye!\n")
            sys.exit(0)

        if not raw.isdigit() or not (1 <= int(raw) <= len(MENU)):
            print(f"\n  \033[91m  Invalid choice - enter 1 to {len(MENU)} or 0 to exit.\033[0m")
            input("  Press Enter to continue ...")
            continue

        idx = int(raw) - 1
        label, handler = MENU[idx]
        print(f"\n  -> \033[1;32m{label}\033[0m\n")

        try:
            handler()
        except Exception as exc:
            print(f"\n  \033[91m[ERROR] {exc}\033[0m")

        print()
        input("  Press Enter to return to the menu ...")


# PHASE 4 

def _ask_number(prompt, default, convert, low, high):
    """Ask for a number. Pressing Enter uses the default value."""
    while True:
        raw = input(f"{prompt} (Enter = {default}): ").strip()
        if not raw:
            return default
        try:
            value = convert(raw)
        except ValueError:
            print("Please enter a number.")
            continue
        if low <= value <= high:
            return value
        print(f"Enter a value between {low} and {high}.")


def _get_phase4_songs():
    
    songs = _get_songs()
    by_id = {song.song_id: song for song in songs}
    while True:
        raw = input("Song IDs to use, separated by commas (Enter = ALL songs): ").strip()
        if not raw:
            return list(songs)
        try:
            ids = [int(value.strip()) for value in raw.split(",") if value.strip()]
        except ValueError:
            print("Enter numeric song IDs separated by commas.")
            continue
        unknown = [song_id for song_id in ids if song_id not in by_id]
        if unknown or not ids:
            print("Unknown song ID(s): " + ", ".join(map(str, unknown)) if unknown
                  else "Enter at least one song ID.")
            continue
        return [by_id[song_id] for song_id in dict.fromkeys(ids)]


def _offer_playlist_tools(chosen):
    
    if not chosen:
        return
    print("\n  Load this playlist into an existing playlist structure?")
    print("    a) Queue (upcoming songs)    b) Singly Linked List    Enter) skip")
    choice = input("  > ").strip().lower()
    if choice == "a":
        from phase4.playlist_bridge import to_queue
        from visualizer import draw_queue
        queue = to_queue(chosen)
        print("  Queue contents:")
        queue.display()
        draw_queue(queue.items, "Phase 4 playlist loaded into the Queue")
    elif choice == "b":
        from phase4.playlist_bridge import to_linked_list
        from visualizer import draw_singly_linked_list
        playlist = to_linked_list(chosen)
        print("  Linked list contents:")
        playlist.display()
        draw_singly_linked_list(playlist.head)


def _get_phase4_duration():
    
    from phase4 import get_duration_limit, set_duration_limit

    stored = get_duration_limit()
    if stored is not None and stored > 0:
        mins = stored // 60
        secs = stored % 60
        print(f"  [Reusing previous duration limit: {mins}m {secs:02d}s ({stored}s)]")
        return stored

    minutes = _ask_number("Time limit in minutes", 30, int, 1, 600)
    budget = minutes * 60
    set_duration_limit(budget)
    return budget


def show_greedy():
    from phase4.greedy import greedy_max_songs
    from visualizer import draw_greedy
    songs = _get_phase4_songs()
    budget = _get_phase4_duration()
    print()
    result = greedy_max_songs(songs, budget, verbose=True)
    print("  [Greedy Optimization] Opening visualisation ...")
    draw_greedy(result)
    _offer_playlist_tools(result["songs"])


def show_knapsack():
    from phase4.dynamic_programming import knapsack_playlist
    from visualizer import draw_knapsack
    songs = _get_phase4_songs()
    budget = _get_phase4_duration()
    print()
    result = knapsack_playlist(songs, budget, verbose=True)
    print("  [Dynamic Programming] Opening visualisation ...")
    draw_knapsack(result)
    _offer_playlist_tools(result["songs"])


def show_analytics_dashboard():
    from dashboard import compute_analytical_insights, plot_analytics_dashboard
    print("  [Analytics Dashboard] Computing insights ...")
    data = _silence(compute_analytical_insights)
    plot_analytics_dashboard(data)


# -- MENU DEFINITION ----------------------------------------------------------

MENU = [
    # ( display label,                     handler )
    # Phase 1
    ("Phase 1 - Singly Linked List",       show_singly_linked_list),
    ("Phase 1 - Doubly Linked List",       show_doubly_linked_list),
    ("Phase 1 - Circular Linked List",     show_circular_linked_list),
    ("Phase 1 - Circular Doubly LL",       show_circular_doubly_linked_list),
    ("Phase 1 - Stack (Recently Played)",  show_stack),
    ("Phase 1 - Queue (Upcoming Songs)",   show_queue),
    # Phase 2
    ("Phase 2 - Binary Tree",              show_binary_tree),
    ("Phase 2 - Tree Traversals",          show_tree_traversals),
    ("Phase 2 - Binary Search Tree",       show_bst),
    ("Phase 2 - Graph",                    show_graph),
    ("Phase 2 - BFS",                      show_bfs),
    ("Phase 2 - DFS",                      show_dfs),
    # Phase 3
    ("Phase 3 - Linear Search",            show_linear_search),
    ("Phase 3 - Binary Search",            show_binary_search),
    ("Phase 3 - Merge Sort",               show_merge_sort),
    ("Phase 3 - Quick Sort",               show_quick_sort),
    ("Phase 3 - Max Heap",                 show_heap),
    ("Phase 3 - Priority Queue",           show_priority_queue),
    # Phase 4
    ("Phase 4 - Greedy (Max Songs)",       show_greedy),
    ("Phase 4 - Dynamic Prog. (Knapsack)", show_knapsack),
    # Dashboard
    ("Analytics Dashboard (all insights)", show_analytics_dashboard),
]


# -- MAIN LOOP ----------------------------------------------------------------

def _print_menu():
    _header()
    current_phase = ""
    for i, (label, _) in enumerate(MENU, start=1):
        phase_prefix = label.split("-")[0].strip()
        if phase_prefix != current_phase:
            if current_phase:
                print()
            _section(phase_prefix)
            current_phase = phase_prefix
        concept = label.split("-", 1)[-1].strip()
        print(f"    \033[1;37m{i:>2}\033[0m.  {concept}")
    print()
    print("     \033[90m 0.  Exit\033[0m")
    print()


def main():
    while True:
        _print_menu()
        try:
            raw = input("  Pick a number: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  Bye!\n")
            sys.exit(0)

        if raw == "0":
            print("\n  Bye!\n")
            sys.exit(0)

        if not raw.isdigit() or not (1 <= int(raw) <= len(MENU)):
            print(f"\n  \033[91m  Invalid choice - enter 1 to {len(MENU)} or 0 to exit.\033[0m")
            input("  Press Enter to continue ...")
            continue

        idx = int(raw) - 1
        label, handler = MENU[idx]
        print(f"\n  -> \033[1;32m{label}\033[0m\n")

        try:
            handler()
        except Exception as exc:
            print(f"\n  \033[91m[ERROR] {exc}\033[0m")

        print()
        input("  Press Enter to return to the menu ...")


if __name__ == "__main__":
    main()

