import sys
import re


def has_part(blueprint, nline, span):
    start, end = span
    for line in range(nline - 1, nline + 2):
        for pos in range(start - 1, end + 1):
            c = blueprint[line][pos]
            if c != "." and not c.isdigit():
                return True
    return False


def extract_part_numbers(blueprint):
    parts = []
    for nline, line in enumerate(blueprint):
        for m in re.finditer(r"\d+", line):
            if has_part(blueprint, nline, m.span()):
                parts.append(int(m.group()))
    return parts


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

    parts = extract_part_numbers(blueprint)
    print(parts)
    print(f"Solution: {sum(parts)}")
