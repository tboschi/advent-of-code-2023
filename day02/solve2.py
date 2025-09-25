import sys
import re
import math


RR = re.compile(r"(\d+) red")
GR = re.compile(r"(\d+) green")
BR = re.compile(r"(\d+) blue")


def process_game(line):
    m = re.findall(r"Game (\d+):", line)
    if not m:
        raise ValueError("wrong format")

    _, _, games = line.partition(":")
    cube = {"red": 0, "green": 0, "blue": 0}
    for game in games.split(";"):
        reds = RR.findall(game)
        if reds:
            cube["red"] = max(cube["red"], int(reds[0]))
        blues = BR.findall(game)
        if blues:
            cube["blue"] = max(cube["blue"], int(blues[0]))
        greens = GR.findall(game)
        if greens:
            cube["green"] = max(cube["green"], int(greens[0]))

    power = math.prod(c for c in cube.values())
    return power


if __name__ == "__main__":
    tot = 0
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            power = process_game(line)
            if not power:
                print(line, power)
            tot += power
    print("Solution:", tot)
