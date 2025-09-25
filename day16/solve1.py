import sys
import itertools

def advance(pos, direction):
    return pos[0] + direction[0], pos[1] + direction[1]

def move(layout, energized, start, direction):
    rows, cols = len(layout), len(layout[0])
    nr, nc = advance(start, direction)
    # nr, nc = start
    while 0 <= nr < rows and 0 <= nc < cols:
        tile = layout[nr][nc]
        energized[nr * rows + nc] = True
        if tile == "-" and direction[1] == 0:
            move(layout, energized, (nr, nc), (0, 1))
            move(layout, energized, (nr, nc), (0, -1))
            continue
        if tile == "|" and direction[0] == 0:
            move(layout, energized, (nr, nc), (1, 0))
            move(layout, energized, (nr, nc), (-1, 0))
            continue
        if tile == "/":
            direction = -nc, -nr
        elif tile == "\\":
            direction = nc, nr
        nr, nc = advance((nr, nc), direction)


def solve(layout):
    energized = [False] * sum(len(r) for r in layout)
    move(layout, energized, (0, 0), (0, 1))
    return sum(energized)

def read(file):
    with open(file) as file:
        return [cl for line in file if (cl := line.strip())]

if __name__ == "__main__":
    puzzle = read(sys.argv[1])
    res = solve(puzzle)
    print(f"Solution {res}")
