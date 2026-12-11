import collections

import python_utils


def d2p1(input_text: str):
    waypoints = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
    }
    
    pos = waypoints["r"]
    distance = 0
    for next in input_text.strip():
        d = (waypoints[next] - pos + 6) % 6
        distance += d if d > 0 else 6
        pos = waypoints[next]
    
    return distance


def d2p2(input_text: str):
    waypoints = "roygbv"
    counts = collections.Counter(input_text.strip())
    pos = "r"
    distance = 0
    while counts:
        if counts[pos] > 0:
            distance += 6 * counts[pos]
            counts[pos] = 0
        else:
            del counts[pos]
            if not counts:
                break
            next = pos
            while counts.get(next, 0) == 0:
                next = waypoints[(waypoints.index(next) - 1) % 6]
            distance += (waypoints.index(next) - waypoints.index(pos) + 6) % 6
            pos = next
            counts[pos] -= 1

    return distance


if __name__ == '__main__':
    day, year = 2, 2026
    txt = python_utils.get_input(day, year)
    print(f'Part 1: {d2p1(txt)}')
    print(f'Part 2: {d2p2(txt)}')
