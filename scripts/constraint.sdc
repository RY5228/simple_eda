set clk_name $vars(clk_name)
set clk_port_name $vars(clk_port_name)
set clk_period_ps $vars(clk_period_ps)
set input_delay_ps 0
set output_delay_ps 0

set clk_port [get_ports $clk_port_name]
create_clock -period $clk_period_ps -name $clk_name $clk_port
set non_clock_inputs [remove_from_collection [all_inputs] $clk_port]

set_input_delay $input_delay_ps -clock $clk_name $non_clock_inputs
set_output_delay $output_delay_ps -clock $clk_name [all_outputs]
