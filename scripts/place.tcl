source $env(SCRIPTS)/vars.tcl

set vars(step) place

setDistributeHost -local
setMultiCpuUsage -localCpu $vars(cores)

set data_dir $vars(data)/$vars(step)
set vars(data_dir) $data_dir
exec mkdir -p $data_dir

set rpt_dir $vars(reports)/$vars(step)
set vars(rpt_dir) $rpt_dir
exec mkdir -p $rpt_dir

source $vars(data)/init/init.enc

set_interactive_constraint_modes [all_constraint_modes -active]
set_input_transition $vars(input_transition) [all_inputs -no_clocks]
set clock_ports [get_object_name [all_clocks]]
if {$clock_ports != ""} { set_input_transition $vars(input_transition_clk) $clock_ports }
set_max_fanout $vars(maxFanOut) [current_design]
set_max_transition $vars(maxTransition) [current_design]
setOptMode -maxLength $vars(maxLength)

setPlaceMode -place_global_place_io_pins true
setPinConstraint -cell *? -side L -layer M4
setPinConstraint -cell *? -side T -layer M5
setPinConstraint -cell *? -side R -layer M4
setPinConstraint -cell *? -side B -layer M5
# setPinConstraint -cell *? -edge 0 -pin $vars(left_ports)
# setPinConstraint -cell *? -edge 1 -pin $vars(top_ports)
# setPinConstraint -cell *? -edge 2 -pin $vars(right_ports)
# setPinConstraint -cell *? -edge 3 -pin $vars(bottom_ports)

place_opt_design -expanded_views -out_dir $vars(rpt_dir)/opt

timeDesign -preCTS -prefix $vars(design) -expandedViews -outDir $vars(rpt_dir) -numPaths $vars(maxPath)

saveDesign -tcon $data_dir/place.enc -compress

report_power -leakage -outfile $vars(rpt_dir)/place_leakage.rpt

checkPlace > $vars(rpt_dir)/checkPlace.rpt

reportCongestion -hotSpot
reportCongestion -overflow

reportIgnoredNets -outfile $vars(rpt_dir)/ignoredNets.rpt

report_net -min_fanout 100 -output $vars(rpt_dir)/netFanout_list.rpt

check_timing -verbose > $vars(rpt_dir)/check_timing.rpt

reportDensityMap -threshold 0.5 > $vars(rpt_dir)/reportDensityMap.rpt

redirect -tee $vars(rpt_dir)/dont_use.rpt {report_preserve -dont_use -obj_type base_cell}

exit 0
