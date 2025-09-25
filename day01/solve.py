import sys

DIGITS = {
    # "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
}

DIGITS.update({str(d): d for d in range(1, 10)})


def first_digit(word):
    best_pos = len(word) + 1
    best_val = 0
    for dig, val in DIGITS.items():
        pos = word.find(dig)
        if pos < 0:
            continue

        if pos < best_pos:
            best_pos = pos
            best_val = val

    return best_val


def last_digit(word):
    best_pos = 0
    best_val = 0
    for dig, val in DIGITS.items():
        pos = word.rfind(dig)
        if pos < 0:
            continue

        if pos >= best_pos:
            best_pos = pos
            best_val = val

    return best_val


if __name__ == "__main__":
    tot = 0
    with open(sys.argv[1]) as file:
        for line in file:
            line = line.strip()
            fd = first_digit(line)
            ld = last_digit(line)
            calib = fd * 10 + ld
            tot += calib

    print("Solution:", tot)
