source $env(SCRIPTS)/vars.tcl

set vars(step) cts

setDistributeHost -local
setMultiCpuUsage -localCpu $vars(cores)

set data_dir $vars(data)/$vars(step)
set vars(data_dir) $data_dir
exec mkdir -p $data_dir

set rpt_dir $vars(reports)/$vars(step)
set vars(rpt_dir) $rpt_dir
exec mkdir -p $rpt_dir

source $vars(data)/place/place.enc

set ctsPath $rpt_dir/CTS

exec mkdir -p $ctsPath

proc set_ccopt_cells_if_any {property cells} {
    if {[llength $cells]} {
        set_ccopt_property $property $cells
    }
}

set_ccopt_cells_if_any buffer_cells $vars(ccopt_buf_cells)
set_ccopt_cells_if_any inverter_cells $vars(ccopt_inv_cells)
set_ccopt_cells_if_any clock_gating_cells $vars(ccopt_icg_cells)
set_ccopt_cells_if_any logic_cells $vars(ccopt_logic_cells)

set_ccopt_property max_fanout $vars(maxFanOut)
set_ccopt_property max_source_to_sink_net_length $vars(maxLength)

create_ccopt_clock_tree_spec -file $data_dir/ccopt.spec

ccopt_design -check_prerequisites

check_ccopt_clock_tree_convergence
report_ccopt_clock_tree_convergence -file $ctsPath/preCTS_clock_tree_convergence.rpt

ccopt_design -outDir $vars(rpt_dir)

report_power -outFile $vars(rpt_dir)/post_opt_power.rpt

report_ccopt_clock_trees -num_cap_violating_pins 100 \
                         -num_fanout_violating_nets 100 \
                         -num_slew_violating_pins 100 \
                         -file $ctsPath/ccopt.clock_trees.rpt
report_ccopt_skew_groups -file $ctsPath/ccopt.skew_groups.rpt
report_ccopt_skew_groups -summary -file $ctsPath/ccopt.skew_groups_summary.rpt

report_ccopt_clock_tree_convergence -file $ctsPath/ccopt.clock_tree_convergence.rpt

checkPlace $vars(rpt_dir)/checkPlace.rpt

reportCongestion -hotSpot
reportCongestion -overflow

reportIgnoredNets -outfile $vars(rpt_dir)/ignoredNets.rpt

report_net -min_fanout 100 -output $vars(rpt_dir)/netFanout_list.rpt

check_timing -verbose > $vars(rpt_dir)/check_timing.rpt

reportDensityMap -threshold 0.5 > $vars(rpt_dir)/reportDensityMap.rpt

redirect -tee $vars(rpt_dir)/dont_use.rpt {report_preserve -dont_use -obj_type base_cell}

violationBrowserReport -no_display_false -report $vars(rpt_dir)/violationBrowser.rpt

timeDesign -postCTS -prefix $vars(design) -expandedViews -outDir $vars(rpt_dir) -numPaths $vars(maxPath)
report_timing -check_type clock_period > $vars(rpt_dir)/min_period.rpt
set_global timing_aocv_analysis_mode separate_data_clock
timeDesign -hold -postCTS -prefix $vars(design) -expandedViews -outDir $vars(rpt_dir) -numPaths $vars(maxPath)
set_global timing_aocv_analysis_mode combine_launch_capture

saveDesign -tcon $data_dir/cts.enc -compress

exit 0
