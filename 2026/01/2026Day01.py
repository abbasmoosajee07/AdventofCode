"""Advent of Code - Day 1, Year 2026
Solution Started: December 1, 2026
Puzzle Link: https://adventofcode.com/2026/day/1
Solution by: Abbas Moosajee
Brief: [Dusty Shed]"""

#!/usr/bin/env python3
from pathlib import Path
from collections import Counter
from math import prod

# Load input file
input_file = "Day01_input.txt"
input_path = Path(__file__).parent / input_file

with input_path.open("r", encoding="utf-8") as f:
    data = f.read().splitlines()

int_data = [int(val) for val in data]
count = Counter(int_data)

print("Part 1:", prod((val for val,_ in count.most_common(3))))
print("Part 2:", prod((val for val,_ in count.most_common()[:-4:-1])))
