import re
import math
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import os

MODE = 1 # 0 for example, 1 for real data

code = ""
code2 = ""

ROOT_DIR = Path(__file__).parent
if MODE == 0:
    input_file = Path(__file__).name[:2] + "_example.txt"
else:
    input_file = Path(__file__).name[:2] + "_data.txt"
with open(ROOT_DIR / input_file) as file:
    lines = file.readlines()

seed = re.findall(r"Seed: ([a-z]+)", lines[0])[0]
pw_start = int(re.findall(r"Password start: (\d+)", lines[1])[0])-1
pw_lenght = int(re.findall(r"Password length: (\d+)", lines[2])[0])

pw_gen = seed
N=0

while len(pw_gen) < pw_start + pw_lenght:
    N += 1
    pw_gen += pw_gen[N-1:N-1+N][::-1]

code = pw_gen[pw_start:pw_start+pw_lenght]

pw_start += 100000000000000
pw_gen_len = len(pw_gen)
while pw_gen_len < pw_start +pw_lenght:
    N += 1
    pw_gen_len += N

def calc_start(id):
    c_pos = pw_start + id
    c_len = pw_gen_len
    c_N = N
    
    while c_pos >= len(pw_gen):
        c_len -= c_N
        if c_len <= c_pos:
            c_pos = (c_N - (c_pos -c_len) -1) + c_N -1
        c_N -= 1
    return pw_gen[c_pos]

with ThreadPoolExecutor(max_workers=pw_lenght) as executor:
    results = list(executor.map(calc_start, range(pw_lenght)))

code2 = "".join(results)

print("\ncode:", code, "\ncode2:", code2)
