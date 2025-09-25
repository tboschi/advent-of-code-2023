import sys
import itertools

def hhash(string):
    tot = 0
    for s in string:
        tot += ord(s)
        tot *= 17
        tot %= 256
    return tot

class Box:
    def __init__(self):
        self._labels = []
        self._foci = []

    def add(self, label, focus):
        if label in self._labels:
            idx = self._labels.index(label)
            self._foci[idx] = focus
        else:
            self._labels.append(label)
            self._foci.append(focus)

    def remove(self, label):
        if label not in self._labels:
            return

        idx = self._labels.index(label)
        self._labels.pop(idx)
        self._foci.pop(idx)

    def power(self):
        return sum(slot * focus for slot, focus in enumerate(self._foci, 1))

def solve(puzzle):
    hashmap = {}
    steps = puzzle[0].split(",")
    for step in steps:
        foc = step[-1]
        if foc.isnumeric():
            label = step[:-2]
            h = hhash(label)
            hashmap.setdefault(h, Box()).add(label, int(foc))
        else:
            label = step[:-1]
            h = hhash(label)
            if h in hashmap:
                hashmap[h].remove(label)
    tot = 0
    for num, box in hashmap.items():
        tot += (num + 1) * box.power()
    return tot

def read(file):
    with open(file) as file:
        return [cl for line in file if (cl := line.strip())]

if __name__ == "__main__":
    puzzle = read(sys.argv[1])
    res = solve(puzzle)
    print(f"Solution {res}")
