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
    numbers = map(int, lines)

    ans1, ans2 = 0, 0

    # Logic goes here
    c = collections.Counter(numbers)

    (x1, _), (y1, _), (z1, _) = c.most_common(3)

    (x2, _), (y2, _), (z2, _) = c.most_common()[:-4:-1]

    ans1 = x1 * y1 * z1
    ans2 = x2 * y2 * z2

    et = time.time()
    print("-t" if args.test else "-i", "t:", round((et - st), 4), ans1, ans2)
