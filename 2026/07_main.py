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

positions = dict()
positions_names = set()

for line in lines:
    # get is at
    if line.find("at") > 0:
        pos = re.findall(r"([A-Z]+) is at (\d+),(\d+)", line)[0]
        positions[pos[0]] = ["at",int(pos[1]),int(pos[2])]
        positions_names.add(pos[0])
    # get from
    elif line.find("from") > 0:
        pos = re.findall(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line)[0]
        positions[pos[0]] = ["from",int(pos[1]),int(pos[2]),pos[3]]
        positions_names.add(pos[0])
        positions_names.add(pos[3])
    # get between
    elif line.find("between") > 0:
        pos = re.findall(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line)[0]
        positions[pos[0]] = ["between",pos[1],pos[2]]
        positions_names.add(pos[0])
        positions_names.add(pos[1])
        positions_names.add(pos[2])
    else:
        print("Error:",line)

def getPosition(name):
    description = positions[name]
    
    if description[0] == "at":
        return (description[1],description[2])
    elif description[0] == "from":
        print(name)
        related = getPosition(description[3])
        return (related[0]+description[1], related[1]+description[2])
    elif description[0] == "between":
        related_0 = getPosition(description[1])
        related_1 = getPosition(description[2])
        return ((related_0[0]+related_1[0])//2, (related_0[1]+related_1[1])//2)
    elif description[0] == "extended":
        print(name)
        related_0 = getPosition(description[1])
        related_1 = getPosition(description[2])
        return ((related_0[0]+2*related_1[0]), (related_0[1]+2*related_1[1]))
    

pos_shovel = getPosition("SHOVEL")
code = str(pos_shovel[0])+","+str(pos_shovel[1])

print(len(positions), len(positions_names))

extended_positions = dict()
for k,v in positions.items():
    if v[0] == "between":
        if v[1] not in positions:
            extended_positions[v[1]] = ["extended",v[2],k]
        if v[2] not in positions:
            extended_positions[v[2]] = ["extended",v[1],k]
    if v[0] == "from":
        if v[3] not in positions or positions[v[3]][0] == "between":
            print(v[3])
            extended_positions[v[3]] = ["from",-v[1],-v[2],k]

positions = positions | extended_positions

print(len(positions), len(positions_names))

pos_x = getPosition("X")
code2 = str(pos_x[0])+","+str(pos_x[1])

print("\ncode:", code, "\ncode2:", code2)
