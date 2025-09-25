import sys
import itertools

def find_mirror(entries):
    def is_reflected(a, b):
        nonlocal smudge
        if not smudge:
            smudge = (a ^ b).bit_count() == 1
            return smudge or a == b
        return a == b

    for idx, b in enumerate(entries[1:], 1):
        smudge = False
        a = entries[idx - 1]
        if not is_reflected(a, b):
            continue
        # check if remaining entries mirror entries so far
        prevs = entries[idx-1::-1]
        nexts = entries[idx:]
        smudge = False
        if all(is_reflected(a, b) for a, b in zip(entries[idx:], entries[idx-1::-1])):
            if smudge:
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
