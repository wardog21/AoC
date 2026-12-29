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

for line in lines:
    code = 0
    code2 = 0

    word = "roygbv"

    def calcDistance(current, target):
        if current == target:
            return len(word)
        
        current_id = word.find(current)
        target_id = word.find(target)

        target_id -= current_id

        if target_id > 0:
            return target_id
        else:
            return target_id + 6

    c = "r"
    for i in range(len(line)-1):
        t = line[i]
        code += calcDistance(c, t)
        c = t


    word2 = "rvbgyo"
    c = "r"
    for i in range(len(word2)):
        if word2[i] in line:
            t = word2[i]
            code2 += calcDistance(c, t)
            c = t
            code2 += (line.count(c)-1)*6
        
    print("\ncode:", code, "\ncode2:", code2)
