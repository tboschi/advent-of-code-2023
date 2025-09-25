import sys
import re

CONDITION = {"red": 12, "green": 13, "blue": 14}

RR = re.compile("(\d+) red")
GR = re.compile("(\d+) green")
BR = re.compile("(\d+) blue")


def check_cubes(cubes):
    for color, number in CONDITION.items():
        if cubes.get(color, 0) > number:
            return False
    return True


def process_game(line):
    m = re.findall(r"Game (\d+):", line)
    if not m:
        raise ValueError("wrong format")

    gameid = int(m[0])

    _, _, games = line.partition(":")
    cubes = []
    for game in games.split(";"):
        cube = {"red": 0, "green": 0, "blue": 0}

        reds = RR.findall(game)
        if reds:
            cube["red"] = int(reds[0])
        blues = BR.findall(game)
        if blues:
            cube["blue"] = int(blues[0])
        greens = GR.findall(game)
        if greens:
            cube["green"] = int(greens[0])

        cubes.append(cube)

    passes = cubes and all(check_cubes(c) for c in cubes)

    return gameid, passes


if __name__ == "__main__":
    tot = 0
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            gid, passes = process_game(line)
            print(line, passes)
            if passes:
                tot += gid
    print("Solution:", tot)
