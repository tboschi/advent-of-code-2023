import sys


def next_value(series):
    lasts = []
    while not all(s == 0 for s in series):
        lasts.append(series[-1])
        series = [b - a for a, b in zip(series, series[1:])]
    return sum(lasts)


if __name__ == "__main__":
    tot = 0
    with open(sys.argv[1]) as file:
        for line in file:
            series = [int(l) for l in line.split()]
            val = next_value(series)
            print(series, val)
            tot += val

    print(f"Solution {tot}")
