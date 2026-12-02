import bisect
import collections
import functools
import heapq
import re
import time
import typing
from argparse import ArgumentParser

if __name__ == "__main__":
    # Driver Code
    parser = ArgumentParser()
    parser.add_argument("-t", "--test", action="store_true")
    args = parser.parse_args()
    with open("./test.txt" if args.test else "./input.txt", "r") as file:
        lines = file.read().strip().splitlines()
    st = time.time()

    # Prepare the data here

    colors = lines[0]

    color_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    freq = collections.Counter(colors)
    last = "r"

    ans1, ans2 = 0, 1

    # Logic goes here

    for c in colors:
        v = color_map[c] - color_map[last]

        ans1 += (6 + v) % 6

        if v == 0:
            ans1 += 6

        last = c

    for c in "rvbgyo":
        f = freq.get(c, 0)
        if f > 0:
            ans2 += (f - 1) * 6
            ans2 += 6
        ans2 -= 1

    et = time.time()
    print("-t" if args.test else "-i", "t:", round((et - st), 4), ans1, ans2)
