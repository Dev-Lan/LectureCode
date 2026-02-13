"""
Benchmark linear vs binary search performance.

Usage:
    python main.py linear                        # linear search with defaults (100k list, 1000 searches)
    python main.py binary                        # binary search with defaults
    python main.py linear -n 500_000             # linear search on a 500k-element list
    python main.py binary -r 5_000               # binary search with 5000 repeated searches
    python main.py linear -n 1_000_000 -r 5_000  # linear search, 1M list, 5000 searches

Options:
    method          Search method: "linear" or "binary"
    -n, --size      Size of the sorted list (default: 100000)
    -r, --repeats   Number of random searches to perform (default: 1000)
"""

import argparse
import random
import time
import sys

from linear_search import contains_linear
from binary_search import contains_binary

SEARCH_FUNCTIONS = {
    "linear": contains_linear,
    "binary": contains_binary,
}


def progress_bar(current, total, bar_length=40, elapsed=0.0):
    fraction = current / total
    filled = int(bar_length * fraction)
    bar = "█" * filled + "░" * (bar_length - filled)
    pct = fraction * 100
    sys.stdout.write(
        f"\r  [{bar}] {pct:5.1f}%  ({current}/{total})  elapsed: {elapsed:.3f}s"
    )
    sys.stdout.flush()


def run_benchmark(search_fn, lst, num_searches, max_value):
    found_count = 0
    start = time.perf_counter()

    for i in range(1, num_searches + 1):
        value = random.randint(0, max_value)
        if search_fn(lst, value):
            found_count += 1

        if i % max(1, num_searches // 100) == 0 or i == num_searches:
            elapsed = time.perf_counter() - start
            progress_bar(i, num_searches, elapsed=elapsed)

    elapsed = time.perf_counter() - start
    print()
    return elapsed, found_count


def main():
    parser = argparse.ArgumentParser(
        description="Compare linear vs binary search performance."
    )
    parser.add_argument(
        "method",
        choices=["linear", "binary"],
        help="Search method to use.",
    )
    parser.add_argument(
        "-n",
        "--size",
        type=int,
        default=100_000,
        help="Size of the sorted list (default: 100000).",
    )
    parser.add_argument(
        "-r",
        "--repeats",
        type=int,
        default=1_000,
        help="Number of searches to perform (default: 1000).",
    )
    args = parser.parse_args()

    search_fn = SEARCH_FUNCTIONS[args.method]
    lst = list(range(args.size))
    max_value = args.size * 2  # half the random values won't be in the list

    print(f"\n  Search method : {args.method}")
    print(f"  List size     : {args.size:,}")
    print(f"  Searches      : {args.repeats:,}\n")
    # print(f"  Search range  : [0, {max_value:,})\n")

    elapsed, found = run_benchmark(search_fn, lst, args.repeats, max_value)

    print(f"\n  Total time : {elapsed:.4f}s\n")
    # print(f"  Avg / search : {elapsed / args.repeats * 1_000_000:.2f}µs")
    # print(
    #     f"  Found      : {found}/{args.repeats} ({found / args.repeats * 100:.1f}%)\n"
    # )


if __name__ == "__main__":
    main()


# def find_index(lst, value):
#     low = 0
#     high = len(lst) - 1

#     while low <= high:
#         mid = low + ((high - low) // 2)
#         if lst[mid] == value:
#             return mid
#         elif lst[mid] < value:
#             low = mid + 1
#         else:
#             high = mid - 1

#     return -1


# print(find_index([7, 8, 4, 3, 9], 3))
# # print(find_index([0, 0, 1, 1, 1], 1))
# # print(find_index([1, 1, 1, 2, 3], 1))
