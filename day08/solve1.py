import sys

if __name__ == "__main__":
    nav = {}
    with open(sys.argv[1]) as file:
        instructions = file.readline().strip()
        for line in file:
            if not line.strip():
                continue
            n0 = line[:3]
            n1 = line[7:10]
            n2 = line[12:15]
            nav[n0] = (n1, n2)
    dirs = [0 if c == "L" else 1 for c in instructions]
    print(dirs)
    print(nav)

    pos = "AAA"
    idx = 0
    while pos != "ZZZ":
        lr = dirs[idx % len(dirs)]
        pos = nav[pos][lr]
        idx += 1

    tot = idx
    print(f"Solution {tot}")
