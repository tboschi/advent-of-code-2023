import sys
import itertools

def hhash(string):
    tot = 0
    for s in string:
        tot += ord(s)
        tot *= 17
        tot %= 256
    return tot

def solve(puzzle):
    tot = 0
    steps = puzzle[0].split(",")
    for step in steps:
        h = hhash(step)
        tot += h

    return tot

def read(file):
    with open(file) as file:
        return [cl for line in file if (cl := line.strip())]

if __name__ == "__main__":
    puzzle = read(sys.argv[1])
    res = solve(puzzle)
    print(f"Solution {res}")
