import sys
import itertools


def move(pipes, pos, nn):
    row, col = pos
    val = pipes[row][col]
    nr, nc = nn
    match val:
        case "S":
            w = nn[0]
        case ".":
            raise StopIteration
        case "|":
            if nn == (0, -1) or nn == (0, 1):
                raise StopIteration
            w = 2 * nn[0]
        case "-":
            if nn == (-1, 0) or nn == (1, 0):
                raise StopIteration
            w = 0
        case "L":
            if nn == (-1, 0) or nn == (0, 1):
                raise StopIteration
            w = nr or nc
            nr, nc = nc, nr
        case "7":
            if nn == (1, 0) or nn == (0, -1):
                raise StopIteration
            w = nr or nc
            nr, nc = nc, nr
        case "J":
            if nn == (-1, 0) or nn == (0, -1):
                raise StopIteration
            w = nr or -nc
            nr, nc = -nc, -nr
        case "F":
            if nn == (0, 1) or nn == (1, 0):
                raise StopIteration
            w = nr or -nc
            nr, nc = -nc, -nr
    row += nr
    col += nc
    return (row, col), (nr, nc), w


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
        ups = [[0] * len(p) for p in pipes]
        loop = [[0] * len(p) for p in pipes]
        try:
            pos = start
            ups[pos[0]][pos[1]] = nn[0]
            do_first = True
            while do_first or start != pos:
                do_first = False
                next_pos, nn, w = move(pipes, pos, nn)
                ups[pos[0]][pos[1]] = w
                loop[pos[0]][pos[1]] = 1
                pos = next_pos
            ups[pos[0]][pos[1]] += nn[0]
            loop[pos[0]][pos[1]] = 1
            break
        except:
            continue

    tot = 0
    for l, u in zip(loop, ups):
        winds = list(itertools.accumulate(u))
        tot += sum(1 for l, w in zip(l, winds) if not l and w != 0)
    print(f"Solution {tot}")
