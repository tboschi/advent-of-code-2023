import sys
import itertools

def find_mirror(entries):

    for idx, entry in enumerate(entries[1:], 1):
        if entries[idx - 1] != entry:
            continue
        # check if remaining entries mirror entries so far
        if all(a == b for a, b in zip(entries[idx:], reversed(entries[:idx]))):
            return idx
    return 0

def process_horizontal(ashrock):
    """ Horizontal line of reflection """
    rows = []
    for line in ashrock:
        num = int(line, 2)
        rows.append(num)
    return find_mirror(rows)

def process_vertical(ashrock):
    """ Vertical line of reflection """
    cols = []
    for c in range(len(ashrock[0])):
        num = int("".join(line[c] for line in ashrock), 2)
        cols.append(num)
    return find_mirror(cols)

def process_ashrock(ashrock):
    pv = process_vertical(ashrock)
    ph = process_horizontal(ashrock)
    return pv + 100 * ph

if __name__ == "__main__":
    tot = 0

    with open(sys.argv[1]) as file:
        ashrock = []
        for line in file:
            line = line.strip().replace("#", "1").replace(".", "0")
            if line:
                ashrock.append(line)
            elif ashrock:
                tot += process_ashrock(ashrock)
                ashrock = []

        if ashrock:
            tot += process_ashrock(ashrock)

    print(f"Solution {tot}")
