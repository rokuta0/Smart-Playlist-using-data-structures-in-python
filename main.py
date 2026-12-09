from data.songs import songs

# DATA
from data.songs import songs


from phase1.singly_linked_list import SinglyLinkedPlaylist
from phase1.doubly_linked_list import DoublyLinkedPlaylist
from phase1.circular_linked_list import CircularLinkedPlaylist
from phase1.circular_doubly_linked_list import CircularDoublyPlaylist

from phase1.stack import Stack
from phase1.queue import Queue

from phase1.recursion import (
    display_recursive,
    display_iterative
)


from phase1.infix_postfix import (
    infix_to_postfix,
    filter_songs
)


print("\n SONG DATA \n")

for song in songs:
    print(song)




print("\n SINGLY LINKED LIST \n")

singly_playlist = SinglyLinkedPlaylist()

for song in songs:
    singly_playlist.append(song)

print("Original playlist:")
singly_playlist.display()

print("\nPrepending a song:")
singly_playlist.prepend(songs[7])
singly_playlist.display()

print("\nInserting a song at position 2:")
singly_playlist.insert(songs[8], 2)
singly_playlist.display()

print("\nSearching for song ID 105:")
found = singly_playlist.search(105)

if found:
    print("Found:", found)

print("\nDeleting song ID 105:")
singly_playlist.delete(105)
singly_playlist.display()

print("\nPop first:")
print(singly_playlist.pop_first())

print("\nPop last:")
print(singly_playlist.pop_last())

singly_playlist.display()



print("\n DOUBLY LINKED LIST \n")

doubly_playlist = DoublyLinkedPlaylist()

for song in songs:
    doubly_playlist.append(song)

print("Forward traversal:")
doubly_playlist.display_forward()

print("\nBackward traversal:")
doubly_playlist.display_backward()

print("\nPrevious/next navigation is possible because each node has:")
print("prev + song + next")

print("\nPop first:")
print(doubly_playlist.pop_first())

print("\nPop last:")
print(doubly_playlist.pop_last())



print("\n CIRCULAR LINKED LIST \n")

circular_playlist = CircularLinkedPlaylist()

for song in songs[:6]:
    circular_playlist.append(song)

print("Circular playlist:")

circular_playlist.display()

print("\nSearching for song ID 103:")

found = circular_playlist.search(103)

if found:
    print("Found:", found)

print("\nPop first:")
print(circular_playlist.pop_first())

print("\nCircular playlist after pop:")
circular_playlist.display()


print("\n CIRCULAR DOUBLY LINKED LIST \n")

circular_doubly_playlist = CircularDoublyPlaylist()

for song in songs[:6]:
    circular_doubly_playlist.append(song)

print("Forward traversal:")
circular_doubly_playlist.display_forward()

print("\nBackward traversal:")
circular_doubly_playlist.display_backward()

print("\nPop first:")
print(circular_doubly_playlist.pop_first())

print("\nPop last:")
print(circular_doubly_playlist.pop_last())


print("\n STACK - RECENTLY PLAYED \n")

recently_played = Stack()

recently_played.push(songs[0])
recently_played.push(songs[2])
recently_played.push(songs[4])
recently_played.push(songs[6])

print("Recently played:")
recently_played.display()

print("\nMost recently played:")
print(recently_played.peek())

print("\nGoing back to previous song:")
print(recently_played.pop())

print("\nRecently played after pop:")
recently_played.display()



print("\n QUEUE - UPCOMING SONGS \n")

upcoming = Queue()

upcoming.enqueue(songs[1])
upcoming.enqueue(songs[3])
upcoming.enqueue(songs[5])
upcoming.enqueue(songs[7])

print("Upcoming songs:")
upcoming.display()

print("\nNext song:")
print(upcoming.front())

print("\nPlaying next song:")
print(upcoming.dequeue())

print("\nRemaining upcoming songs:")
upcoming.display()



print("\n RECURSION \n")

recursive_playlist = SinglyLinkedPlaylist()

for song in songs[:7]:
    recursive_playlist.append(song)

print("Recursive traversal:")


print("\nIterative traversal:")



print("\n  INFIX TO POSTFIX \n")

expression = "rating > 4.7 AND genre == R&B"

print("Infix expression:")
print(expression)

postfix = infix_to_postfix(expression)

print("\nPostfix expression:")
print(postfix)



#phase 2



from data.songs import songs

from phase2.binary_tree import BinaryTree, TreeNode
from phase2.bst import SongBST

print("\n BINARY TREE ")


tree = BinaryTree()

tree.root = TreeNode("Music")

tree.root.left = TreeNode("Hip-Hop")
tree.root.right = TreeNode("R&B")

tree.root.left.left = TreeNode("Rap")
tree.root.left.right = TreeNode("Trap")

tree.root.right.left = TreeNode("Soul")
tree.root.right.right = TreeNode("Pop")


print("Preorder:")
tree.preorder(tree.root)

print("\nInorder:")
tree.inorder(tree.root)

print("\nPostorder:")
tree.postorder(tree.root)


    
print("\n BINARY SEARCH TREE ")

song_tree = SongBST()

for song in songs:
    song_tree.insert(song)

print("Inserted songs by song ID.")

print("\nSongs in sorted order:")
song_tree.inorder(song_tree.root)

print("\nSearching for Song ID 105:")

result = song_tree.search(105)

if result:
    print("Song found:")
    print(result)
else:
    print("Song not found.")

print("\n--- PREORDER ---")
song_tree.preorder(song_tree.root)

print("\n--- INORDER ---")
song_tree.inorder(song_tree.root)

print("\n--- POSTORDER ---")
song_tree.postorder(song_tree.root)

print("\nBST visualization:")
from visualizer import draw_bst
draw_bst(song_tree.root, "Song BST (ordered by song ID)")

print("\nDeleting Song ID 105:")
song_tree.delete(105)
print("Songs in sorted order after deletion:")
song_tree.inorder(song_tree.root)

print("\nBST visualization after deleting Song ID 105:")
draw_bst(song_tree.root, "Song BST after deleting ID 105")




from phase2.graph import SongGraph
from phase2.bfs import bfs
from phase2.dfs import dfs

print("\n===== GRAPH =====")

song_graph = SongGraph()

song_graph.add_song(101)
song_graph.add_song(102)
song_graph.add_song(103)
song_graph.add_song(104)
song_graph.add_song(105)

song_graph.add_connection(101, 102)
song_graph.add_connection(101, 103)
song_graph.add_connection(102, 104)
song_graph.add_connection(103, 105)

print("\nAdjacency List:")


bfs_result = bfs(song_graph.graph, 101)




print("\nDFS Traversal:")
dfs(song_graph.graph, 101)

dfs_result = dfs(song_graph.graph, 101)



print()


# ==========================================================
# PHASE 3  -  SEARCHING, SORTING, HEAP, PRIORITY QUEUE
# ==========================================================

from phase3.linear_search import linear_search
from phase3.binary_search import binary_search, is_sorted_by_id
from phase3.merge_sort import merge_sort
from phase3.quick_sort import quick_sort
from phase3.heap import MaxHeap
from phase3.priority_queue import PriorityQueue



print("\n\n################ PHASE 3 ################")

# Collect Phase 3 input before running any of its algorithms. Enter song IDs
# separated by commas (for example: 101, 104, 107). The IDs select records
# from the project dataset, so all Phase 3 operations work on the same input.
song_ids = {song.song_id for song in songs}
while True:
    raw_ids = input("Enter song IDs for Phase 3, separated by commas: ").strip()
    try:
        selected_ids = [int(value.strip()) for value in raw_ids.split(",") if value.strip()]
        if not selected_ids:
            raise ValueError
        unknown_ids = [song_id for song_id in selected_ids if song_id not in song_ids]
        if unknown_ids:
            print(f"Unknown song ID(s): {', '.join(map(str, unknown_ids))}. Try again.")
            continue
        phase3_songs = [song for song_id in selected_ids
                        for song in songs if song.song_id == song_id]
        break
    except ValueError:
        print("Please enter one or more numeric song IDs separated by commas.")

while True:
    try:
        target = int(input("Enter a song ID to search for: ").strip())
        break
    except ValueError:
        print("Please enter a numeric song ID.")
print("Phase 3 input:", [song.song_id for song in phase3_songs])

# ----------------------------------------------------------
# 1. LINEAR SEARCH
# ----------------------------------------------------------
print("\n===== 1. LINEAR SEARCH =====")

print(f"Searching for song_id {target}, checking one song at a time:")

index, checked = linear_search(phase3_songs, target)

if index != -1:
    print(f"Found at index {index}: {phase3_songs[index]}")
else:
    print("Song not found.")

         

# ----------------------------------------------------------
# 2. BINARY SEARCH
# ----------------------------------------------------------
print("\n===== 2. BINARY SEARCH =====")

# Demo list: playlist ordered by RATING, so song_ids are jumbled
by_rating, _ = quick_sort(phase3_songs, "rating", verbose=False)

print("\nA) Playlist ordered by rating:", [s.song_id for s in by_rating])
print("   Sorted by song_id?", is_sorted_by_id(by_rating))
print(f"   Binary search for {target} on UNSORTED data:")

index, steps = binary_search(by_rating, target)

if index == -1:
    if any(song.song_id == target for song in phase3_songs):
        print(f"   Result: NOT found - but song {target} is in the playlist!")
    else:
        print(f"   Result: song {target} is not in the selected playlist.")
    print("   Binary search only works on sorted data.")



# Sort by song_id first (Merge Sort), then search again
by_id, _ = merge_sort(by_rating, "song_id", verbose=False)

print("\nB) After sorting by song_id:", [s.song_id for s in by_id])
print("   Sorted by song_id?", is_sorted_by_id(by_id))
print(f"   Binary search for {target} on SORTED data:")

index, steps = binary_search(by_id, target)

if index != -1:
    print(f"   Found at index {index}: {by_id[index]}")



# ----------------------------------------------------------
# 3. MERGE SORT
# ----------------------------------------------------------
print("\n===== 3. MERGE SORT =====")
print("Input: playlist ordered by rating")
print("Sorting by song_id:\n")

sorted_by_id, merge_tree = merge_sort(by_rating, "song_id")

print("\nResult:", [s.song_id for s in sorted_by_id])



# ----------------------------------------------------------
# 4. QUICK SORT
# ----------------------------------------------------------
print("\n===== 4. QUICK SORT =====")
print("Input: Phase 3 playlist")
print("Sorting by rating (one pivot: the last song in each partition):\n")

print("Ratings before:", [s.rating for s in phase3_songs])

sorted_by_rating, quick_steps = quick_sort(phase3_songs, "rating")

print("\nRatings after :", [s.rating for s in sorted_by_rating])


print("\n===== 5. MAX HEAP =====")

print(f"\nInserting {min(8, len(phase3_songs))} songs one by one:")

heap = MaxHeap()

for song in phase3_songs[:8]:
    heap.insert(song)



print("\nPeek (highest rated):", heap.peek())



print("\nExtracting the max twice:")

print("Removed:", heap.extract_max())
print("Removed:", heap.extract_max())

print("\nHeap after extractions:")




print("\nbuild_heap (heapify) on a plain list:")

heap2 = MaxHeap()
heap2.build_heap(phase3_songs[:8])


print("\n 6. PRIORITY QUEUE ")

pq = PriorityQueue()

# songs arrive in this order, NOT sorted by rating
arrival_order = phase3_songs[:6]

print("\nEnqueue (arrival order):")
for song in arrival_order:
    print(f"  arrived: {song.song_id} (rating {song.rating})")
    pq.enqueue(song)

print("\nPriority queue (highest rating first):")
pq.display()

print("\nPeek:", pq.peek())



print("\nDequeue twice:")
print("Playing:", pq.dequeue())
print("Playing:", pq.dequeue())




from phase4.dynamic_programming import knapsack_playlist
from phase4.greedy import greedy_max_songs
from phase4.playlist_bridge import to_queue
from phase4 import set_duration_limit

print("\n\n PHASE 4 ")


def p4_ask(prompt, default, convert):
    """Ask for a number; pressing Enter uses the default."""
    while True:
        text = input(f"{prompt} (Enter = {default}): ").strip()
        if not text:
            return default
        try:
            value = convert(text)
            if value > 0:
                return value
        except ValueError:
            pass
        print("Please enter a positive number.")


p4_minutes = p4_ask("Playlist time limit in minutes", 30, int)
p4_budget = p4_minutes * 60
set_duration_limit(p4_budget)

print("\n GREEDY ALGORITHM (MAX SONGS OPTIMIZATION) ")
print(f"Goal: Select maximum songs fitting within {p4_minutes} minutes ({p4_budget}s).\n")

p4_greedy = greedy_max_songs(songs, p4_budget, verbose=True)


print("\n DYNAMIC PROGRAMMING (0/1 KNAPSACK) ")
print(f"Goal: Select the best combination of songs to maximize total rating within {p4_minutes} minutes ({p4_budget}s).\n")

p4_dp = knapsack_playlist(songs, p4_budget, verbose=True)

print(" PHASE 4 RESULT LOADED INTO THE PHASE 1 QUEUE ")
p4_queue = to_queue(p4_dp["songs"])
print("Upcoming songs (the DP optimal playlist):")
p4_queue.display()
