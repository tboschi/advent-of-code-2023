import sys
import math


if __name__ == "__main__":
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            if "Time" in line:
                time = int("".join(line.partition(":")[2].split()))
            elif "Distance" in line:
                distance = int("".join(line.partition(":")[2].split()))

    print(time, distance)

    nogo = 0
    for n in range(time // 2):
        nogo += 1
        if n * (time - n) > distance:
            break

    tot = (time // 2 - nogo) + (time % 2)
    print(f"Solution {tot}")
