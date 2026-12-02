"""Advent of Code - Day 2, Year 2026
Solution Started: December 2, 2026
Puzzle Link: https://adventofcode.com/2026/day/2
Solution by: Abbas Moosajee
Brief: [Fulminating Farmland]"""

#!/usr/bin/env python3
from pathlib import Path
from collections import Counter

# Load input file
input_file = "Day02_input.txt"
input_path = Path(__file__).parent / input_file

with input_path.open("r", encoding="utf-8") as f:
    data = f.read().splitlines()

class Farmland:
    farm = "roygbv"
    def __init__(self, prog):
        self.prog = prog

    def move_robot(self, inp_program = None):
        base = self.farm
        use_prog = self.prog if inp_program is None else inp_program
        steps = 0
        pos = 0
        size = len(base)

        for n, targ in enumerate(use_prog, start=1):
            # distance forward to the next occurrence of targ, strictly > 0
            moves = next(d for d in range(1, size + 1) if base[(pos + d) % size] == targ)
            new_pos = (pos + moves) % size

            pos = new_pos
            steps += moves

        return steps

    def maxed_moves(self) -> int:
        order= self.farm
        line = self.prog
        distance = len(order) * len(line) - len(order) + 1
        reversed_sort_order = order[1:] + order[0]
        for color in reversed_sort_order:
            if color in line:
                break
            distance += 1
        return distance

print("Part 1:", Farmland(data[0]).move_robot())
print("Part 2:", Farmland(data[0]).maxed_moves())