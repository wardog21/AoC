import re
import math
from pathlib import Path

MODE = 1 # 0 for example, 1 for real data

code = 0
code2 = 0

ROOT_DIR = Path(__file__).parent
if MODE == 0:
    input_file = Path(__file__).name[:2] + "_example.txt"
else:
    input_file = Path(__file__).name[:2] + "_data.txt"
with open(ROOT_DIR / input_file) as file:
    lines = file.readlines()

width = len(lines[0])-1
height = len(lines)

for y in range(height-1):
    for x in range(width-1):
        if lines[y][x] == "#":
            max_size = min(height-y, width-x)
            for s in range(1,max_size):
                if (lines[y][x+s] == "#") and (lines[y+s][x] == "#") and (lines[y+s][x+s] == "#"):
                    code += 1

            for y2 in range(y, height):
                for x2 in range (x+1, width):
                    if lines[y2][x2] == "#":
                        w = x2-x
                        h = y2-y
                        if (x - h >= 0) and (y + w + h < height):
                            if (lines[y + w][x - h] == "#") and (lines[y + w + h][x - h + w] == "#"):
                                code2 += 1

        
print("\ncode:", code, "\ncode2:", code2)
