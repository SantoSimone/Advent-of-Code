import itertools
import re

import python_utils


def solve_one(display, cmd):
    if cmd == "[bksp]":
        new_display = display[:-1] if len(display) > 1 else "0"
    elif cmd == "[oct]":
        new_display = oct(int(display))[2:]
    elif cmd.startswith("[/"):
        new_display = str(int(display) // int(re.findall(r"\d+", cmd)[0]))
    elif cmd.startswith("[*"):
        new_display = str(int(display) * int(re.findall(r"\d+", cmd)[0]))
    elif "->" in cmd:
        l, r = re.findall(r"\d+", cmd)
        new_display = display.replace(l, r)
    else:
        num = re.findall(r"\d+", cmd)[0]
        new_display = display + num if display != "0" else num
    
    return new_display if len(new_display) <= 4 else display
    

def d5p1(input_text: str):
    cmds = re.findall(r"\[.*?\]", input_text)

    results = set()
    for group in itertools.permutations(cmds * 3, 3):
        display = "0"
        for cmd in group:
            display = solve_one(display, cmd)
        results.add(int(display))

    return sum(results)


def d5p2(input_text: str):
    cmds = re.findall(r"\[.*?\]", input_text)

    results = set()
    q = ["0"]
    for display in q:
        if int(display) in results:
            continue
        
        results.add(int(display))
        for cmd in cmds:
            new_display = solve_one(display, cmd)
            q.append(new_display)
            
    return sum(results)


if __name__ == "__main__":
    day, year = 5, 2026
    txt = python_utils.get_input(day, year)
    print(f"Part 1: {d5p1(txt)}")
    print(f"Part 2: {d5p2(txt)}")
