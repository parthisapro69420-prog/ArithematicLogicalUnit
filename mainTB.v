`include "main.v"
module main_tb;

  reg [2:0] opcode;
  reg [7:0] A, B;
  wire [7:0] Y;
  wire carry_out;
  reg [7:0] mem [0:2]; 
  main uut (
    .opcode(opcode),
    .A(A),
    .B(B),
    .Y(Y),
    .carry_out(carry_out)
  );

  initial begin
    $dumpfile("main.vcd");
    $dumpvars;

    $readmemb("input.txt", mem);

    opcode = mem[0][2:0]; 
    A = mem[1];
    B = mem[2];

    #1;
    $display("opcode = %b", opcode);
    $display("A      = %b (%0d)", A, A);
    $display("B      = %b (%0d)", B, B);
    $display("carry  = %b", carry_out);
    $display("Y      = %b (%0d)", Y, Y);
    $display("full   = %b_%b", carry_out, Y);

    #100 $finish;
  end

endmodule
