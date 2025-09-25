import sys
import itertools

def solve(puzzle):
    ncols = len(puzzle[0])
    occupied = [len(puzzle) + 1] * ncols
    totload = [0] * ncols
    for r, row in enumerate(puzzle):
        load = len(puzzle) - r
        for c, p in enumerate(row):
            if p == ".":
                continue
            if p == "O":
                occupied[c] -= 1
                totload[c] += occupied[c]
            elif p == "#":
                occupied[c] = load

    return sum(totload)

def read(file):
    with open(file) as file:
        return [cl for line in file if (cl := line.strip())]

if __name__ == "__main__":
    puzzle = read(sys.argv[1])
    res = solve(puzzle)
    print(f"Solution {res}")
