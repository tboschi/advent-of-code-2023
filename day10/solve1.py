import sys
import math


def move(pipes, pos, nn):
    row, col = pos
    val = pipes[row][col]
    nr, nc = nn
    match val:
        case ".":
            raise StopIteration
        case "|":
            pass
        case "-":
            pass
        case "L":
            if nn == (-1, 0):
                raise StopIteration
            if nn == (0, 1):
                raise StopIteration
            nr, nc = nc, nr
        case "7":
            if nn == (1, 0):
                raise StopIteration
            if nn == (0, -1):
                raise StopIteration
            nr, nc = nc, nr
        case "J":
            if nn == (-1, 0):
                raise StopIteration
            if nn == (0, -1):
                raise StopIteration
            nr, nc = -nc, -nr
        case "F":
            if nn == (0, 1):
                raise StopIteration
            if nn == (1, 0):
                raise StopIteration
            nr, nc = -nc, -nr
    row += nr
    col += nc
    return (row, col), (nr, nc)


if __name__ == "__main__":
    pipes = []
    start = (0, 0)
    with open(sys.argv[1]) as file:
        for row, line in enumerate(file):
            line = line.strip()
            pos = line.find("S")
            if pos >= 0:
                start = (row, pos)
            pipes.append(line)

    for nn in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
        try:
            dist = 0
            pos = start
            do_first = True
            while do_first or start != pos:
                do_first = False
                pos, nn = move(pipes, pos, nn)
                dist += 1
            break
        except:
            continue

    tot = math.ceil(dist / 2)
    print(f"Solution {tot}")
