"""Advent of Code - Day 3, Year 2026
Solution Started: December 3, 2026
Puzzle Link: https://adventofcode.com/2026/day/3
Solution by: Abbas Moosajee
Brief: [Foggy Forest]"""

#!/usr/bin/env python3
from pathlib import Path
from collections import defaultdict
# Load input file
input_file = "Day03_input.txt"
input_path = Path(__file__).parent / input_file

with input_path.open("r", encoding="utf-8") as f:
    data = f.read().splitlines()

class ForestGrid:
    def __init__(self, raw_map):
        self.raw_map = raw_map
        self.parse_grid(raw_map)

    def parse_grid(self, raw_map):
        map_dict = defaultdict(str)
        for row_no, row_data in enumerate(raw_map):
            for col_no, char in enumerate(row_data):
                map_dict[(row_no, col_no)] = char
        map_size = max(map_dict)
        self.map_dict = map_dict
        self.map_size = map_size[0] + 1, map_size[1] + 1

    def check_squares(self, coord, mult):
        for dr, dc in [(0,0), (0,1), (1,0), (1,1)]:
            ndr, ndc = (dr * mult), (dc * mult)
            check_coord = coord[0] + ndr, coord[1] + ndc
            if self.map_dict.get(check_coord) != "#":
                return False
        return True

    def count_squares(self):
        square_count = 0
        ROWS, COLS = self.map_size
        for (row_c, col_c), char in self.map_dict.items():
            if char != "#":
                continue
            for sq_mult in range(1, min(ROWS - row_c, COLS - col_c)):
                if self.check_squares((row_c, col_c), sq_mult):
                    square_count += 1
        return square_count

    def check_rotated_squares(self, coord, a, b):
        row, col = coord
        corners = [
            (row,         col),          # p
            (row + a,     col + b),      # p + v
            (row + a - b, col + a + b),  # p + v + w
            (row - b,     col + a),      # p + w
        ]
        return all(self.map_dict.get(c) == "#" for c in corners)

    def count_rotated_squares(self):
        count = 0
        limit = max(self.map_size)
        for coord, char in self.map_dict.items():
            if char != "#":
                continue
            for a in range(1, limit):
                for b in range(1, limit):
                    if self.check_rotated_squares(coord, a, b):
                        count += 1
        return count

forest = ForestGrid(data)
base_sqs = forest.count_squares()
rot_sqs = forest.count_rotated_squares()

print("Part 1:", base_sqs)
print("Part 2:", base_sqs + rot_sqs)