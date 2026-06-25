import shutil
import subprocess
import sys
from pathlib import Path

OPERATIONS = {
    "000": "ADDITION",
    "001": "SUBTRACTION",
    "010": "AND",
    "100": "OR",
    "011": "XOR",
    "101": "NAND",
    "110": "NOR",
    "111": "XNOR",
}


def read_binary(prompt, width):
    while True:
        value = input(prompt).strip().replace("_", "")
        if not value:
            print("Input cannot be empty.")
        elif any(bit not in "01" for bit in value):
            print("Use binary digits only: 0 or 1.")
        elif len(value) > width:
            print(f"Use at most {width} bits.")
        else:
            return value.zfill(width)


print('''

 ---- WELCOME TO ALU IMPLEMENTATION ----
|                                        |
|      000 - ADDITION                    |
|      001 - SUBTRACTION                 |
|      010 - AND OPERATION               |
|      100 - OR OPERATION                |
|      011 - XOR OPERATION               |
|      101 - NAND OPERATION              |
|      110 - NOR OPERATION               |
|      111 - XNOR OPERATION              |
|                                        |
 ---------------------------------------
      
''')

opcode = read_binary("Enter opcode (3 bits): ", 3)
if opcode not in OPERATIONS:
    print(f"Unknown opcode: {opcode}")
    sys.exit(1)

print('''
      
 ---------------------------------------
|      ENTER THE VALUES IN BINARY        |
 ---------------------------------------
      
''')

A = read_binary("Enter A (up to 8 bits): ", 8)
B = read_binary("Enter B (up to 8 bits): ", 8)
with open('input.txt', 'w') as f:
    f.write(f"{opcode}\n{A}\n{B}\n")

icarus_bin = Path("C:/iverilog/bin")
if icarus_bin.exists():
    import os

    os.environ["PATH"] = f"{os.environ['PATH']};{icarus_bin}"

if not shutil.which("iverilog") or not shutil.which("vvp"):
    print("Icarus Verilog was not found. Install it or add it to PATH, then run again.")
    sys.exit(1)

print(f"\nRunning {OPERATIONS[opcode]} with A={A} and B={B}\n", flush=True)
subprocess.run(["iverilog", "-o", "main", "mainTB.v"], check=True)
subprocess.run(["vvp", "main"], check=True)

print('''
      
 ---------------------------------------
|                                       |
|      CREATED BY :                     |
|      - Adarsh                         |
|      - Yashvardhan Dhaka              |
|      - Arindam Singh                  |
|      - Kavit Shukla                   |
|      - Saksham Gupta                  |
|                                       |
 ---------------------------------------
      
''')
