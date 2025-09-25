import sys


def next_value(series):
    firsts = []
    while not all(s == 0 for s in series):
        firsts.append(series[0])
        series = [b - a for a, b in zip(series, series[1:])]
    print(firsts)
    ret = 0
    for idx, f in enumerate(firsts):
        ret += (-1) ** idx * f
    return ret


if __name__ == "__main__":
    tot = 0
    with open(sys.argv[1]) as file:
        for line in file:
            series = [int(l) for l in line.split()]
            val = next_value(series)
            print(series, val)
            tot += val

    print(f"Solution {tot}")
