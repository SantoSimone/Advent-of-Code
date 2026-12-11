import itertools

import python_utils


def solve_one(txt: str):
    window_length = 1
    while window_length <= len(txt):
        groups = itertools.zip_longest(
            *itertools.batched(txt, window_length), fillvalue="?"
        )
        code = ""
        for g in groups:
            items = set(g)
            items.discard("?")
            if len(items) <= 1:
                code += items.pop() if items else "?"
            else:
                window_length += 1
                break
        else:
            return len(code)
    raise ValueError("No valid code found")


def d4p1(lines: list[str]):
    operations = sum(solve_one(line) for line in lines)

    return operations


def d4p2(lines: list[str]):
    long_txt = "".join(lines)
    return solve_one(long_txt)


if __name__ == "__main__":
    day, year = 4, 2026
    lines = python_utils.get_input_as_lines(day, year)
    print(f"Part 1: {d4p1(lines)}")
    print(f"Part 2: {d4p2(lines)}")
