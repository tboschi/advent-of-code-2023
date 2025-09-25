import sys


def process_card(line):
    win, _, mine = line.partition(":")[2].partition("|")
    win_numbers = set(int(n) for n in win.split())
    mine_numbers = [int(n) for n in mine.split()]

    points = 0
    for num in mine_numbers:
        if num in win_numbers:
            points += 1
    return points


if __name__ == "__main__":
    multipliers = [1]
    tot = 0
    with open(sys.argv[1]) as file:
        for index, line in enumerate(file):
            if multipliers:
                mul, *multipliers = multipliers
            else:
                mul = 1
            print(line.strip())
            matches = process_card(line.strip())
            print("Match", matches)
            for n in range(matches):
                if len(multipliers) <= n:
                    multipliers.append(1)
                multipliers[n] += mul
            print(mul, multipliers)
            tot += mul
    print("Solution:", tot)
