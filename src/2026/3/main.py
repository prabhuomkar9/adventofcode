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
    mat = [[c == "#" for c in line] for line in lines]
    side = len(mat)

    ans1, ans2 = 0, 0

    # Logic goes here

    for xi in range(side - 1):
        for xj in range(xi + 1, side):
            s = xj - xi
            for yi in range(side - s):
                yj = yi + s
                if mat[xi][yi] and mat[xi][yj] and mat[xj][yi] and mat[xj][yj]:
                    ans1 += 1
                    ans2 += 1

    for xi in range(side - 1):
        for xj in range(xi + 1, side):
            for yi in range(side - 1):
                for yj in range(yi + 1, side):
                    dx = xj - xi
                    dy = yj - yi
                    xk1, xk2 = xi + dy, xj + dy
                    yk1, yk2 = yi - dx, yj - dx
                    if (
                        xk2 < side
                        and yk1 >= 0
                        and mat[xi][yi]
                        and mat[xj][yj]
                        and mat[xk1][yk1]
                        and mat[xk2][yk2]
                    ):
                        ans2 += 1

    et = time.time()
    print("-t" if args.test else "-i", "t:", round((et - st), 4), ans1, ans2)
