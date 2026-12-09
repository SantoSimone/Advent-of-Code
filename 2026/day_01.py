import collections

import python_utils


def d1p1(input_text: str):
    ids = python_utils.parse_ints(input_text)
    counts = collections.Counter(ids)
    
    return python_utils.multiply(i for i, _ in counts.most_common(3))


def d1p2(input_text: str):
    ids = python_utils.parse_ints(input_text)
    counts = collections.Counter(ids)
    ordered = sorted(counts.items(), key=lambda x: x[1], reverse=False)
    
    return python_utils.multiply(i for i, _ in ordered[:3])


if __name__ == '__main__':
    day, year = 1, 2026
    txt = python_utils.get_input(day, year)
    print(f'Part 1: {d1p1(txt)}')
    print(f'Part 2: {d1p2(txt)}')
