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

ids_dict = dict()

for line in lines:
    id = int(line)

    if id in ids_dict:
        ids_dict[id] = ids_dict[id] + 1
    else:
        ids_dict[id] = 1

code = math.prod(dict(sorted(ids_dict.items(), key=lambda x: x[1], reverse=True)[:3]).keys())
code2 = math.prod(dict(sorted(ids_dict.items(), key=lambda x: x[1], reverse=False)[:3]).keys())
    
print("\ncode:", code, "\ncode2:", code2)
