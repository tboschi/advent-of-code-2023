import sys
import itertools

def tilt_north_rotate_east(platform):
    side = len(platform[0])
    occupied = [0] * side
    newplatform = [["."] * len(r) for r in platform]
    for r, row in enumerate(platform):
        for c, p in enumerate(row):
            if p == ".":
                continue
            if p == "O":
                newplatform[c][occupied[c]] = "O"
                occupied[c] += 1
            elif p == "#":
                newplatform[c][r] = "#"
                occupied[c] = r + 1

    return ["".join(reversed(row)) for row in newplatform]

def full_cycle(puzzle):
    for _ in range(4):
        puzzle = tilt_north_rotate_east(puzzle)
    return puzzle

def compute_load(flatform, side):
    return sum(side - n // side for n, p in enumerate(flatform) if p == "O")


def solve(platform):
    ncycles = 1000000000
    side = len(platform[0])
    history = []
    cycleindex = 0
    for c in range(ncycles):
        platform = full_cycle(platform)

        h = "".join(platform)
        if h in history and cycleindex == 0:
            cycleindex = history.index(h)
            break
        history.append(h)

    history = history[cycleindex:]
    futurecycle = (ncycles - 1 - cycleindex) % len(history)
    future = history[futurecycle]
    return compute_load(future, side)


def read(file):
    with open(file) as file:
        return [cl for line in file if (cl := line.strip())]

if __name__ == "__main__":
    puzzle = read(sys.argv[1])
    res = solve(puzzle)
    print(f"Solution {res}")
