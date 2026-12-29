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

lights = {}

for line in lines:
    A = line[:line.find("-")]
    B = line[line.find("-")+1:-1].split(",")

    if A in lights:
        lights[A] = lights[A] | set(B)
    else:
        lights[A] = set(B)

    for b in B:
        if b in lights:
            lights[b].add(A)
        else:
            lights[b] = {A}


corners = [k for k,v in lights.items() if len(v) == 2]

startingCorner = 2
startingBorder = min(lights[corners[startingCorner]])

grid = [[corners[startingCorner], startingBorder]]

while len(lights[grid[0][-1]]) > 2:
    for t in lights[grid[0][-1]]:
        if t not in grid[0] and len(lights[t]) < 4:
            grid[0].append(t)
            break

while len(grid)*len(grid[0]) < len(lights):
    grid.append([])
    for i in range(len(grid[0])):
        for t in lights[grid[-2][i]]:
            if t not in grid[-2]:
                if len(grid) > 2:
                    if t in grid[-3]:
                        continue
                grid[-1].append(t)

code = grid[len(grid)//2][len(grid[0])//2]

offset_y = 20
offset_x = 26

### adjust
# for i in (["1","2","3"]):
#     y = [j for j,row in enumerate(grid) if i in row][0]
#     x = [j for j,col in enumerate(grid[y]) if col == i][0]
#     print(i,y+offset_y,x+offset_x)

y = [i for i,row in enumerate(grid) if "2026" in row][0]
x = [i for i,col in enumerate(grid[y]) if col == "2026"][0]
code2 = str(y+offset_y)+","+str(x+offset_x)

print("\ncode:", code, "\ncode2:", code2)
