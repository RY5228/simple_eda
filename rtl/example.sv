// SRAM macros from pdk/sram/config/design/example.json:
//   ["16", "64", "1"] -> SRAM1RW16x64  (16-deep x 64-wide, single port)
//   ["64", "16", "2"] -> SRAM2RW64x16  (64-deep x 16-wide, dual port)

module example_top (
    input         clk,
    input         reset,
    input  [ 3:0] counter_in,
    output [ 3:0] counter_out,
    output [15:0] mem_out
);

    reg [3:0] counter;
    reg       buf_we;
    reg [3:0] buf_addr;
    reg [63:0] buf_wdata;

    reg       scratch_we;
    reg [5:0] scratch_waddr;
    reg [15:0] scratch_wdata;

    wire [3:0] mix = counter ^ counter_in;
    wire [63:0] buf_rdata;
    wire [15:0] scratch_rdata;

    always @(posedge clk or posedge reset) begin
        if (reset) begin
            counter <= 0;
        end else begin
            counter <= counter + 4'd1;
        end
    end

    assign counter_out = counter;

    always @(posedge clk or posedge reset) begin
        if (reset) begin
            buf_we     <= 1'b0;
            buf_addr   <= 4'd0;
            buf_wdata  <= 64'd0;
        end else begin
            buf_we     <= (counter == 4'h8);
            buf_addr   <= counter[3:0];
            buf_wdata  <= {56'd0, mix, counter};
        end
    end

    always @(posedge clk or posedge reset) begin
        if (reset) begin
            scratch_we     <= 1'b0;
            scratch_waddr  <= 6'd0;
            scratch_wdata  <= 16'd0;
        end else begin
            scratch_we     <= (counter[3:0] == 4'hF);
            scratch_waddr  <= {2'b0, counter[3:0]};
            scratch_wdata  <= {12'd0, mix};
        end
    end

    SRAM1RW16x64 u_data_buf (
        .CE  (clk),
        .WEB (~buf_we),
        .OEB (buf_we),
        .CSB (1'b0),
        .A   (buf_addr),
        .I   (buf_wdata),
        .O   (buf_rdata)
    );

    SRAM2RW64x16 u_scratch (
        .CE  (clk),
        .WEB (~scratch_we),
        .OEB (scratch_we),
        .CSB (1'b0),
        .AR  ({2'b0, counter[3:0]}),
        .AW  (scratch_waddr),
        .I   (scratch_wdata),
        .O   (scratch_rdata)
    );

    assign mem_out = scratch_rdata ^ buf_rdata[15:0] ^ {12'd0, mix};

endmodule
