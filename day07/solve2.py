import sys
from collections import Counter

facevalue = {
    "J": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "T": 10,
    "Q": 11,
    "K": 12,
    "A": 13,
}


def score(hand):
    c = Counter(hand)
    js = c["J"]
    del c["J"]
    count = sorted(c.values(), reverse=True)
    count += [0] * (len(hand) - len(count))
    if count[0] + js == 1:
        value = 0  # high card
    elif count[0] + js == 2 and count[1] == 1:
        value = 1  # one pair
    elif count[0] == 2 and count[1] == 2 and js == 0:
        value = 2  # two pairs
    elif count[0] + js == 3 and count[1] == 1:
        value = 3  # three of a kind
    elif count[0] + js == 3 and count[1] == 2:
        value = 4  # full house
    elif count[0] + js == 4:
        value = 5  # four of a kind
    elif count[0] + js == 5:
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
    for rank, (hand, bid) in enumerate(hands, 1):
        tot += rank * bid
    print(f"Solution: {tot}")
