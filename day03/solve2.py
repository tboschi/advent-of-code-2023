import sys
import re


def get_gears(blueprint, nline, span):
    pos = span[0]
    gears = []
    for line in range(nline - 1, nline + 2):
        for m in re.finditer(r"\d+", blueprint[line]):
            start, end = m.span()
            if start - 1 <= pos < end + 1:
                gears.append(int(m.group()))
    return gears


def extract_gear_ratios(blueprint):
    ratios = []
    for nline, line in enumerate(blueprint):
        for g in re.finditer(r"\*", line):
            gears = get_gears(blueprint, nline, g.span())
            if len(gears) == 2:
                print(nline, gears)
                ratios.append(gears[0] * gears[1])
    return ratios


if __name__ == "__main__":
    tot = 0

    blueprint = []
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            blueprint.append(f".{line}.")
    width = len(blueprint[0])
    blueprint.insert(0, "." * width)
    blueprint.append("." * width)

    ratios = extract_gear_ratios(blueprint)
    print(ratios)
    print(f"Solution: {sum(ratios)}")
