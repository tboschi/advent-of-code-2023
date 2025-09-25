import functools
import re
import sys

@functools.cache
def make_regex(hint):
    return re.compile(f"(?=([.?][?#]{{{hint}}})([?.]|$))")

@functools.cache
def matcher(parts, hints):
    if not hints:
        if "#" in parts:
            return 0
        return 1
    elif not parts:
        return 0

    hint, hints = hints[0], hints[1:]
    R = make_regex(hint)
    count = 0
    for m in R.finditer(f".{parts}"):
        s, _ = m.span()
        e = s + hint + 1
        prev = parts[:s]
        piece = parts[s:e]
        rest = parts[e:]
        if "#" in prev:
            break
        r = matcher(rest, hints)
        count += r
        if piece[0] == "#":
            break
        if "#" in piece and piece[-1] == ".":
            break
    return count


def solve(lines):
    tot = 0
    for line in lines:
        parts, _, instr = line.partition(" ")
        parts = "?".join(parts for _ in range(5))
        hints = tuple(int(h) for h in instr.split(",")) * 5
        r = matcher(parts, hints)
        tot += r
    return tot

def read(file):
    with open(file) as file:
        return [cl for line in file if (cl := line.strip())]

if __name__ == "__main__":
    puzzle = read(sys.argv[1])
    res = solve(puzzle)
    print(f"Solution {res}")
