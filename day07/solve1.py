import sys
from collections import Counter

facevalue = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "T": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14,
}


def score(hand):
    count = sorted(Counter(hand).values(), reverse=True)
    if count[0] == 1:
        value = 0  # high card
    elif count[0] == 2 and count[1] == 1:
        value = 1  # one pair
    elif count[0] == 2 and count[1] == 2:
        value = 2  # two pairs
    elif count[0] == 3 and count[1] == 1:
        value = 3  # three of a kind
    elif count[0] == 3 and count[1] == 2:
        value = 4  # full house
    elif count[0] == 4:
        value = 5  # four of a kind
    elif count[0] == 5:
        value = 6  # five of a kind

    return [value] + [facevalue[h] for h in hand]


if __name__ == "__main__":
    hands = []
    with open(sys.argv[1]) as file:
        for line in file:
            parts = line.split()
            if not parts:
                continue
            hand, bid = parts
            hands.append((hand, int(bid)))

    hands.sort(key=lambda h: score(h[0]))
    tot = 0
    for rank, (_, bid) in enumerate(hands, 1):
        tot += rank * bid
    print(f"Solution: {tot}")
