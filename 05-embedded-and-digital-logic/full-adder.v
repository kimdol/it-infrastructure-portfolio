// Gate-equivalent Verilog for the one-bit Quartus full-adder exercise.
module full_adder (
    input wire A_n,
    input wire B_n,
    input wire carry_in,
    output wire S_n,
    output wire C_n
);
    wire first_sum;
    wire first_carry;
    wire second_carry;

    xor (first_sum, A_n, B_n);
    and (first_carry, A_n, B_n);
    xor (S_n, first_sum, carry_in);
    and (second_carry, first_sum, carry_in);
    or (C_n, first_carry, second_carry);
endmodule
