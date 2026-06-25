# 8-Bit Arithmetic Logic Unit (ALU) Implementation 💾
### CURRENTLY LOOKING TO IMPLEMENT VEDIC MATHEMATICS TO IT (WE WILL LOVE A GOOD PR 💗)
## Overview 📝

This project implements an 8-bit Arithmetic Logic Unit (ALU) using Verilog, along with a testbench to verify its functionality. The ALU performs common arithmetic (addition, subtraction) and logic (AND, OR, XOR, NAND, NOR, XNOR) operations on two 8-bit input buses based on selection inputs.

## Prerequisites 🛠️

- Verilog compiler (e.g., Icarus Verilog)
- Simulation tool (e.g., GTKWave)
- Python (for input handling)

## Running the Simulation ▶️

1. Clone the repository:

   ```bash
   git clone https://github.com/not-adarsh/ArithematicLogicalUnit.git
   ```

2. In case you are using Icarus Verilog:
    - Move this folder to `C:/iverilog/bin` folder on **Windows**.
    - Move this folder to `usr/iverilog/bin` folder on **Linux**.

3. Navigate to the project directory:

   ```bash
   cd ArithematicLogicalUnit
   ```

4. Run the Python script to compile and simulate the Verilog code:

   ```bash
   python main.py
   ```

5. Enter manual binary inputs when prompted:

   ```text
   Enter opcode (3 bits): 000
   Enter A (up to 8 bits): 00001010
   Enter B (up to 8 bits): 00000011
   ```

   Short binary values are accepted and padded to 8 bits automatically, so `1010`
   is treated as `00001010`.

   Opcode map:

   ```text
   000 - ADDITION
   001 - SUBTRACTION
   010 - AND
   100 - OR
   011 - XOR
   101 - NAND
   110 - NOR
   111 - XNOR
   ```

   Arithmetic operations also print `carry` and `full`. For addition,
   `full` is the 9-bit result made from `carry` followed by `Y`.

## Contributors 👥

- Adarsh
- Yashvardhan Dhaka
- Arindam Singh
- Kavit Shukla
- Saksham Gupta

## GitHub Repository 🌐

[ArithematicLogicalUnit](https://github.com/not-adarsh/ArithematicLogicalUnit.git)

## REFERENCE ℹ️

For more detailed documentation, please refer to [this Google Docs document](https://docs.google.com/document/d/1Rwwk8pRlKEFDAfGIxl2h4GcjchPHSH-_R2WrBlWzMzM/edit?usp=sharing).
