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

buttons = []

bs = re.findall(r"\[.*?\]", lines[0])

def addNumber(c,A):
    if c == 0:
        c = A
    else:
        c *= 10
        c += A
    return c

def multiNumber(c,A):
    return c * A

def devNumber(c,A):
    return c // A

def replaceNumber(c,A,B):
    return int(str(c).replace(A,B))

def octal(c):
    return int(format(c, "o"))

def backspace(c):
    return c // 10

for b in bs:
    addNumberButton = re.findall(r"\[[0-9]\]", b)
    for fb in addNumberButton:
        buttons.append(lambda c, A=int(fb[1]): addNumber(c,A))

    multiNumberButton = re.findall(r"\[\*[0-9]\]", b)
    for fb in multiNumberButton:
        buttons.append(lambda c, A=int(fb[2]): multiNumber(c,A))

    devNumberButton = re.findall(r"\[\/[0-9]\]", b)
    for fb in devNumberButton:
        buttons.append(lambda c, A=int(fb[2]): devNumber(c,A))

    replaceNumberButton = re.findall(r"\[[0-9]->[0-9]\]", b)
    for fb in replaceNumberButton:
        buttons.append(lambda c, A=fb[1], B=fb[4]: replaceNumber(c,A,B))

    octButton = re.findall(r"\[oct\]", b)
    for fb in octButton:
        buttons.append(lambda c: octal(c))

    bkspButton = re.findall(r"\[bksp\]", b)
    for fb in bkspButton:
        buttons.append(lambda c: backspace(c))


reachableNumbers = {0}
for i in range(3):
    newNumbers = set()
    for b in buttons:
        for n in reachableNumbers:
            newNumbers.add(b(n))
    reachableNumbers = reachableNumbers | newNumbers
code = sum(reachableNumbers)

reachableNumbers = {0}
while True:
    newNumbers = set()
    for b in buttons:
        for n in reachableNumbers:
            calc = b(n)
            if calc < 10000:
                newNumbers.add(calc)
    if newNumbers.issubset(reachableNumbers):
        break
    reachableNumbers = reachableNumbers | newNumbers
code2 = sum(reachableNumbers)
        
print("\ncode:", code, "\ncode2:", code2)
