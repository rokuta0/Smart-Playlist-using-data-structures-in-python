

import os
import matplotlib.pyplot as plt
import numpy as np

from data.songs import songs
from phase3.quick_sort import quick_sort
from phase3.merge_sort import merge_sort
from phase3.linear_search import linear_search
from phase3.binary_search import binary_search
from phase3.heap import MaxHeap
from phase3.priority_queue import PriorityQueue


def compute_analytical_insights():
    """
    Computes all analytical metrics using project sorting and searching algorithms.
    Returns a dictionary of structured insight data.
    """
    total_songs = len(songs)


    sorted_by_rating_asc, _ = quick_sort(list(songs), attribute="rating", verbose=False)
    sorted_by_rating_desc = list(reversed(sorted_by_rating_asc))

    top_5_rated = sorted_by_rating_desc[:5]
    bottom_5_rated = sorted_by_rating_desc[-5:]


    elite_tier = [s for s in songs if s.rating >= 4.8]
    popular_tier = [s for s in songs if 4.6 <= s.rating < 4.8]
    standard_tier = [s for s in songs if s.rating < 4.6]


    sorted_by_duration, _ = merge_sort(list(songs), attribute="duration", verbose=False)
    shortest_song = sorted_by_duration[0]
    longest_song = sorted_by_duration[-1]
    median_duration = sorted_by_duration[len(sorted_by_duration) // 2].duration
    total_duration_sec = sum(s.duration for s in songs)
    avg_duration_sec = total_duration_sec / total_songs

    # Pacing distribution
    short_tracks = [s for s in sorted_by_duration if s.duration < 200]
    medium_tracks = [s for s in sorted_by_duration if 200 <= s.duration <= 300]
    long_tracks = [s for s in sorted_by_duration if s.duration > 300]

    
    sorted_by_id, _ = merge_sort(list(songs), attribute="song_id", verbose=False)

    benchmark_targets = [
        ("First Track (Best Linear)", sorted_by_id[0].song_id),
        ("Quarter Track", sorted_by_id[len(sorted_by_id) // 4].song_id),
        ("Median Track", sorted_by_id[len(sorted_by_id) // 2].song_id),
        ("Last Track (Worst Linear)", sorted_by_id[-1].song_id),
        ("Unlisted ID (Worst Case)", 999),
    ]

    search_benchmark_results = []
    total_linear_steps = 0
    total_binary_steps = 0

    import contextlib
    import io

    with contextlib.redirect_stdout(io.StringIO()):
        for label, target_id in benchmark_targets:
            # Linear search on unsorted / raw list
            idx_lin, checked_lin = linear_search(songs, target_id)
            lin_steps = len(checked_lin)

            # Binary search on merge-sorted list
            idx_bin, steps_bin = binary_search(sorted_by_id, target_id)
            bin_steps = len(steps_bin)

            total_linear_steps += lin_steps
            total_binary_steps += bin_steps

            savings = ((lin_steps - bin_steps) / lin_steps * 100) if lin_steps > 0 else 0
            search_benchmark_results.append({
                "label": label,
                "target_id": target_id,
                "linear_steps": lin_steps,
                "binary_steps": bin_steps,
                "reduction_pct": savings
            })

        pq = PriorityQueue()
        pq.heap.verbose = False
        for s in songs:
            pq.enqueue(s)
        
        pq_top_stream = []
        # Peek top 5 stream tracks
        temp_heap = MaxHeap(verbose=False)
        temp_heap.items = list(pq.heap.items)
        for _ in range(min(5, temp_heap.size())):
            pq_top_stream.append(temp_heap.extract_max())

    avg_efficiency_gain = (
        ((total_linear_steps - total_binary_steps) / total_linear_steps * 100)
        if total_linear_steps > 0 else 0
    )

    genres = {}
    for s in songs:
        if s.genre not in genres:
            genres[s.genre] = {"count": 0, "total_rating": 0.0, "total_duration": 0}
        genres[s.genre]["count"] += 1
        genres[s.genre]["total_rating"] += s.rating
        genres[s.genre]["total_duration"] += s.duration

    genre_summary = {}
    for g, gdata in genres.items():
        genre_summary[g] = {
            "count": gdata["count"],
            "avg_rating": round(gdata["total_rating"] / gdata["count"], 2),
            "avg_duration": round(gdata["total_duration"] / gdata["count"], 1),
            "share_pct": round(gdata["count"] / total_songs * 100, 1),
        }

    # Artist aggregation
    artists = {}
    for s in songs:
        if s.artist not in artists:
            artists[s.artist] = {"count": 0, "ratings": []}
        artists[s.artist]["count"] += 1
        artists[s.artist]["ratings"].append(s.rating)

    top_artists = sorted(artists.items(), key=lambda x: (x[1]["count"], np.mean(x[1]["ratings"])), reverse=True)[:5]

    avg_catalog_rating = round(sum(s.rating for s in songs) / total_songs, 2)

    return {
        "total_songs": total_songs,
        "avg_rating": avg_catalog_rating,
        "total_duration_sec": total_duration_sec,
        "avg_duration_sec": avg_duration_sec,
        "top_5_rated": top_5_rated,
        "bottom_5_rated": bottom_5_rated,
        "elite_tier_count": len(elite_tier),
        "popular_tier_count": len(popular_tier),
        "standard_tier_count": len(standard_tier),
        "shortest_song": shortest_song,
        "longest_song": longest_song,
        "median_duration": median_duration,
        "short_tracks_count": len(short_tracks),
        "medium_tracks_count": len(medium_tracks),
        "long_tracks_count": len(long_tracks),
        "sorted_by_duration": sorted_by_duration,
        "sorted_by_rating_desc": sorted_by_rating_desc,
        "search_benchmark": search_benchmark_results,
        "avg_efficiency_gain": avg_efficiency_gain,
        "genre_summary": genre_summary,
        "top_artists": top_artists,
        "pq_top_stream": pq_top_stream,
    }


def print_analytical_report(data):
    
    total_mins = data["total_duration_sec"] // 60
    total_secs = data["total_duration_sec"] % 60

    print("\n" + "=" * 70)
    print("        MUSIC SYSTEM ANALYTICS REPORT  (SEARCHING & SORTING)")
    print("=" * 70)

    print("\n[1] CATALOG SUMMARY KPIS")
    print(f"  * Total Tracks Cataloged : {data['total_songs']}")
    print(f"  * Average Track Rating   : {data['avg_rating']} / 5.0")
    print(f"  * Total Playtime Runtime : {total_mins}m {total_secs}s ({data['total_duration_sec']}s)")
    print(f"  * Average Track Length   : {data['avg_duration_sec']:.1f}s (Median: {data['median_duration']}s)")

    print("\n[2] QUICK SORT INSIGHTS: RATING HIERARCHY")
    print("  Top 5 Highest Rated Tracks (Elite Playback Tier):")
    for i, s in enumerate(data["top_5_rated"], 1):
        print(f"    {i}. [{s.rating}*] {s.title} - {s.artist} ({s.genre}, {s.duration}s)")
    print(f"\n  Tier Distribution:")
    print(f"    - Elite Tier (>= 4.8)    : {data['elite_tier_count']} songs ({data['elite_tier_count']/data['total_songs']*100:.1f}%)")
    print(f"    - Popular Tier (4.6-4.7) : {data['popular_tier_count']} songs ({data['popular_tier_count']/data['total_songs']*100:.1f}%)")
    print(f"    - Standard Tier (< 4.6)  : {data['standard_tier_count']} songs ({data['standard_tier_count']/data['total_songs']*100:.1f}%)")

    print("\n[3] MERGE SORT INSIGHTS: DURATION & PACING PROFILE")
    print(f"  * Shortest Song: '{data['shortest_song'].title}' by {data['shortest_song'].artist} ({data['shortest_song'].duration}s)")
    print(f"  * Longest Song : '{data['longest_song'].title}' by {data['longest_song'].artist} ({data['longest_song'].duration}s)")
    print(f"  * Track Pacing Breakdown:")
    print(f"    - Radio/Fast (< 200s)  : {data['short_tracks_count']} songs")
    print(f"    - Standard (200-300s)  : {data['medium_tracks_count']} songs")
    print(f"    - Extended/Epic (>300s): {data['long_tracks_count']} songs")

    print("\n[4] SEARCHING BENCHMARK: LINEAR SEARCH vs BINARY SEARCH")
    print("  " + "-" * 64)
    print(f"  {'Test Case Target':<26} | {'Target ID':<9} | {'Linear':<7} | {'Binary':<7} | {'Speedup':<8}")
    print("  " + "-" * 64)
    for b in data["search_benchmark"]:
        print(f"  {b['label']:<26} | {b['target_id']:<9} | {b['linear_steps']:<7} | {b['binary_steps']:<7} | {b['reduction_pct']:>6.1f}%")
    print("  " + "-" * 64)
    print(f"  >> Overall Search Complexity Reduction: {data['avg_efficiency_gain']:.1f}% less operations with Binary Search!")

    print("\n[5] GENRE ANALYTICS")
    print("  " + "-" * 55)
    print(f"  {'Genre':<12} | {'Tracks':<6} | {'Share':<6} | {'Avg Rating':<10} | {'Avg Duration':<12}")
    print("  " + "-" * 55)
    for g, gdata in data["genre_summary"].items():
        print(f"  {g:<12} | {gdata['count']:<6} | {gdata['share_pct']:>4.1f}% | {gdata['avg_rating']:<10} | {gdata['avg_duration']:<10}s")
    print("  " + "-" * 55)

    print("\n[6] TOP ARTISTS BY CATALOG REPRESENTATION")
    for artist, adata in data["top_artists"]:
        avg_r = sum(adata["ratings"]) / len(adata["ratings"])
        print(f"  * {artist:<18}: {adata['count']} track(s), Avg Rating: {avg_r:.2f}")

    print("=" * 70 + "\n")


def plot_analytics_dashboard(data, save_path=None):
    """
    Renders an aesthetically rich, multi-panel Matplotlib dashboard displaying
    all searching, sorting, and data-structure insights.
    """
    # Configure Matplotlib styling
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["axes.edgecolor"] = "#d1d5db"
    plt.rcParams["axes.linewidth"] = 1.0

    fig = plt.figure(figsize=(16, 10), facecolor="#f8fafc")
    fig.canvas.manager.set_window_title("Music System Analytics Dashboard - DSA Insights")

    # Layout grid: 3 rows x 2 columns
    gs = fig.add_gridspec(3, 2, hspace=0.38, wspace=0.25,
                          left=0.06, right=0.95, top=0.91, bottom=0.06)

    # Main Title Header
    fig.suptitle(
        "MUSIC CATALOG ANALYTICS DASHBOARD: SEARCHING & SORTING INSIGHTS",
        fontsize=16, fontweight="bold", color="#1e293b", y=0.96
    )

    ax1 = fig.add_subplot(gs[0, 0])
    top_songs = data["top_5_rated"][::-1]  # Reverse so #1 is at top of bar chart
    labels = [f"{s.title}\n({s.artist})" for s in top_songs]
    ratings = [s.rating for s in top_songs]
    colors = ["#3b82f6", "#2563eb", "#1d4ed8", "#1e40af", "#172554"]

    bars = ax1.barh(labels, ratings, color=colors, height=0.6, edgecolor="#1e293b", linewidth=0.8)
    ax1.set_xlim(4.0, 5.05)
    ax1.set_xlabel("Rating (Stars)", fontsize=9, fontweight="bold", color="#475569")
    ax1.set_title("1. Top Tracks Ranked via QuickSort (O(n log n))", fontsize=11, fontweight="bold", color="#1e3a8a", pad=8)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)

    for bar, r in zip(bars, ratings):
        ax1.text(bar.get_width() + 0.02, bar.get_y() + bar.get_height() / 2,
                 f"{r:.2f} *", va="center", ha="left", fontsize=9, fontweight="bold", color="#1e293b")

    ax2 = fig.add_subplot(gs[0, 1])
    sorted_durations = [s.duration for s in data["sorted_by_duration"]]
    x_indices = range(1, len(sorted_durations) + 1)

    ax2.plot(x_indices, sorted_durations, marker="o", markersize=4,
             color="#0d9488", linewidth=2, label="Song Durations (Ascending)")
    ax2.fill_between(x_indices, sorted_durations, color="#99f6e4", alpha=0.4)

    # Reference lines for pacing
    ax2.axhline(200, color="#f59e0b", linestyle="--", linewidth=1.2, label="Radio Cutoff (200s)")
    ax2.axhline(300, color="#ef4444", linestyle="--", linewidth=1.2, label="Extended Cutoff (300s)")
    ax2.axhline(data["avg_duration_sec"], color="#6366f1", linestyle=":", linewidth=1.5,
                label=f"Avg: {data['avg_duration_sec']:.0f}s")

    ax2.set_xlabel("Songs (Sorted by Duration via MergeSort)", fontsize=9, fontweight="bold", color="#475569")
    ax2.set_ylabel("Duration (Seconds)", fontsize=9, fontweight="bold", color="#475569")
    ax2.set_title("2. Duration & Pacing Profile via MergeSort (O(n log n))", fontsize=11, fontweight="bold", color="#115e59", pad=8)
    ax2.legend(loc="upper left", fontsize=8, frameon=True, facecolor="#ffffff")
    ax2.grid(True, linestyle="--", alpha=0.5)

    ax3 = fig.add_subplot(gs[1, 0])
    benchmarks = data["search_benchmark"]
    bench_labels = [b["label"].replace(" Track", "").replace(" (Worst Case)", "") for b in benchmarks]
    lin_steps = [b["linear_steps"] for b in benchmarks]
    bin_steps = [b["binary_steps"] for b in benchmarks]

    x = np.arange(len(bench_labels))
    width = 0.35

    rects1 = ax3.bar(x - width/2, lin_steps, width, label="Linear Search O(n)", color="#f87171", edgecolor="#991b1b")
    rects2 = ax3.bar(x + width/2, bin_steps, width, label="Binary Search O(log n)", color="#34d399", edgecolor="#065f46")

    ax3.set_ylabel("Steps / Comparisons Taken", fontsize=9, fontweight="bold", color="#475569")
    ax3.set_title("3. Search Operations Benchmark: Linear vs Binary Search", fontsize=11, fontweight="bold", color="#991b1b", pad=8)
    ax3.set_xticks(x)
    ax3.set_xticklabels(bench_labels, fontsize=8, rotation=12, ha="right")
    ax3.legend(loc="upper left", fontsize=8, frameon=True, facecolor="#ffffff")
    ax3.grid(axis="y", linestyle="--", alpha=0.5)

    for r in rects1:
        h = r.get_height()
        ax3.text(r.get_x() + r.get_width()/2, h + 0.4, f"{int(h)}", ha="center", va="bottom", fontsize=8, color="#7f1d1d")
    for r in rects2:
        h = r.get_height()
        ax3.text(r.get_x() + r.get_width()/2, h + 0.4, f"{int(h)}", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#064e3b")

    ax4 = fig.add_subplot(gs[1, 1])
    genre_names = list(data["genre_summary"].keys())
    genre_counts = [data["genre_summary"][g]["count"] for g in genre_names]
    genre_ratings = [data["genre_summary"][g]["avg_rating"] for g in genre_names]

    x = np.arange(len(genre_names))
    width = 0.35

    ax4_sub = ax4.twinx()
    bars_g = ax4.bar(x - width/2, genre_counts, width, label="Song Count", color="#818cf8", edgecolor="#3730a3")
    lines_r = ax4_sub.plot(x + width/2, genre_ratings, color="#e11d48", marker="s", linewidth=2, label="Avg Rating")

    ax4.set_ylabel("Number of Songs", fontsize=9, fontweight="bold", color="#3730a3")
    ax4_sub.set_ylabel("Average Rating (Stars)", fontsize=9, fontweight="bold", color="#e11d48")
    ax4_sub.set_ylim(4.0, 5.0)
    ax4.set_xticks(x)
    ax4.set_xticklabels(genre_names, fontsize=9, fontweight="bold")
    ax4.set_title("4. Genre Distribution & Quality Breakdown", fontsize=11, fontweight="bold", color="#3730a3", pad=8)
    ax4.grid(axis="y", linestyle="--", alpha=0.4)

    # Combine legends
    lines, labels = ax4.get_legend_handles_labels()
    lines2, labels2 = ax4_sub.get_legend_handles_labels()
    ax4.legend(lines + lines2, labels + labels2, loc="upper right", fontsize=8, frameon=True, facecolor="#ffffff")

    ax5 = fig.add_subplot(gs[2, :])
    ax5.axis("off")

    total_mins = data["total_duration_sec"] // 60
    total_secs = data["total_duration_sec"] % 60
    top_song = data["top_5_rated"][0]

    kpi_card_text = (
        f"KEY PROJECT TAKEAWAYS & DATA STRUCTURE INSIGHTS\n"
        f"-----------------------------------------------------------------------------------------------------------------------------------------\n"
        f"* Total Dataset Size   : {data['total_songs']} Songs across {len(data['genre_summary'])} Genres\n"
        f"* Playtime Footprint   : {total_mins} mins {total_secs} secs  |  Average Song Duration: {data['avg_duration_sec']:.1f}s\n"
        f"* Catalog Rating Mean  : {data['avg_rating']} / 5.0  |  Elite Tier Tracks (>=4.8): {data['elite_tier_count']} songs ({data['elite_tier_count']/data['total_songs']*100:.1f}% of catalog)\n"
        f"* Highest Rated Track  : '{top_song.title}' by {top_song.artist} ({top_song.rating}* Rating)\n"
        f"* Search Efficiency    : Binary Search delivers an average {data['avg_efficiency_gain']:.1f}% reduction in comparisons vs Linear Search!\n"
        f"* Sorting Complexity   : QuickSort partitioned ratings in O(n log n)  |  MergeSort stabilized duration pacing in O(n log n)\n"
        f"* Dynamic Queue Engine : MaxHeap priority extraction ensures highest rated tracks are served first with O(log n) guarantees"
    )

    ax5.text(0.01, 0.95, kpi_card_text, fontsize=9.5, family="monospace",
             verticalalignment="top", color="#0f172a",
             bbox=dict(boxstyle="round,pad=0.8", facecolor="#e2e8f0", edgecolor="#64748b", linewidth=1.5))

    # Save to disk if requested or by default
    default_save_path = save_path or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "dashboard_insights.png"
    )
    fig.savefig(default_save_path, dpi=200, bbox_inches="tight")
    plt.show()


def run_dashboard():
    
    data = compute_analytical_insights()
    print_analytical_report(data)
    plot_analytics_dashboard(data)


if __name__ == "__main__":
    run_dashboard()
