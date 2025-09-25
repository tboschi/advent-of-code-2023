import sys
import math


if __name__ == "__main__":
    times = []
    distances = []

    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            if "Time" in line:
                for sd in line.partition(":")[2].split():
                    times.append(int(sd))
                continue
            elif "Distance" in line:
                for sd in line.partition(":")[2].split():
                    distances.append(int(sd))

    tot = 1
    for t, d in zip(times, distances):
        w = 0
        for n in range(t):
            if n * (t - n) > d:
                w += 1
        tot *= w

    print(times)
    print(distances)
    print(f"Solution {tot}")
