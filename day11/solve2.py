import sys
import math
import re
import itertools

if __name__ == "__main__":
    expand = 1000000
    row = 0
    cols = []
    stars = []
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            if "#" not in line:
                row += expand
                continue
            pos = [m.start() for m in re.finditer("#", line)]
            cols.extend(pos)
            stars.extend((row, c) for c in pos)
            row += 1

    max_col = max(cols)
    colset = sorted(set(range(max_col)) - set(cols))
    while colset:
        col = colset.pop()
        stars = [(r, c + expand - 1 if c > col else c) for r, c in stars]

    print(stars)

    tot = 0
    for p1, p2 in itertools.combinations(stars, 2):
        dist = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
        tot += dist
    print(f"Solution {tot}")
