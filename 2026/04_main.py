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

def countInstructionLength(line):
    instructionLength = 0

    for insl in range(1,len(line)+1):
        ins = [list(line[i:i+insl].ljust(insl, "?")) for i in range(0,len(line),insl)]
        valid = True
        for i in range(1,len(ins)):
            for ii in range(insl):
                if ins[0][ii] == "?":
                    ins[0][ii] = ins[i][ii]
                    continue
                elif ins[i][ii] == "?":
                    continue
                elif ins[0][ii] != ins[i][ii]:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            instructionLength += insl
            break

    return instructionLength


for line in lines:
    code += countInstructionLength(line[:-1])

code2 = countInstructionLength("".join([line[:-1] for line in lines]))
        
print("\ncode:", code, "\ncode2:", code2)
