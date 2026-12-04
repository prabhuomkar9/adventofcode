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

    ans1, ans2 = 0, 0

    # Logic goes here

    for line in lines:
        i, j, k = 0, 0, 0
        map = {}

        while k < len(line):
            if line[k] == "?" or line[k] == map.get(j, line[j]):
                j = (j + 1) % (i + 1)
            elif map.get(j, line[j]) == "?":
                map[j] = line[k]
                j = (j + 1) % (i + 1)
            else:
                i, j, k = i + 1, 0, i + 1
                map.clear()
            k += 1

        ans1 += i + 1

    barcode = "".join(lines)
    i, j, k = 0, 0, 0
    map = {}

    while k < len(barcode):
        if barcode[k] == "?" or barcode[k] == map.get(j, barcode[j]):
            j = (j + 1) % (i + 1)
        elif map.get(j, barcode[j]) == "?":
            map[j] = barcode[k]
            j = (j + 1) % (i + 1)
        else:
            i, j, k = i + 1, 0, i + 1
            map.clear()
        k += 1

    ans2 += i + 1

    et = time.time()
    print("-t" if args.test else "-i", "t:", round((et - st), 4), ans1, ans2)
