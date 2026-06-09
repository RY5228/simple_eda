source $env(SCRIPTS)/vars.tcl

set vars(step) route

setDistributeHost -local
setMultiCpuUsage -localCpu $vars(cores)

set data_dir $vars(data)/$vars(step)
set vars(data_dir) $data_dir
exec mkdir -p $data_dir

set rpt_dir $vars(reports)/$vars(step)
set vars(rpt_dir) $rpt_dir
exec mkdir -p $rpt_dir

source $vars(data)/cts/cts.enc

setAnalysisMode -analysisType onChipVariation -cppr both

setDelayCalMode -SIAware false

if {[info exists vars(antenna_diode)] && $vars(antenna_diode) ne "" && [llength [dbGet head.libCells.name $vars(antenna_diode) -e]]} {
    setNanoRouteMode -routeInsertAntennaDiode true
    setNanoRouteMode -routeInsertDiodeForClockNets true
    setNanoRouteMode -routeAntennaCellName $vars(antenna_diode)
} else {
    setNanoRouteMode -routeInsertAntennaDiode false
    setNanoRouteMode -routeInsertDiodeForClockNets false
    puts "INFO: no antenna diode cell configured for ASAP7; skipping diode insertion"
}

# Keep NanoRoute in a plain routing mode for the compact ASAP7 example. Timing/SI
# driven route invokes extra track-assignment repair that does not converge well
# with this reduced tech kit.
setNanoRouteMode  -routeWithTimingDriven false
setNanoRouteMode  -routeWithSiDriven false
setNanoRouteMode  -droutePostRouteSwapVia none

# set pg_nets [list $vars(power_nets) $vars(ground_nets)]
# puts "INFO: reconnecting PG block/core pins before signal routing for nets $pg_nets"
# sroute \
#     -nets $pg_nets \
#     -connect {blockPin corePin} \
#     -blockPin all \
#     -blockPinTarget {nearestTarget} \
#     -corePinTarget {stripe} \
#     -allowJogging 1 \
#     -allowLayerChange 1 \
#     -layerChangeRange {M1 M9} \
#     -targetViaLayerRange {M1 M9} \
#     -crossoverViaLayerRange {M1 M9}

# Keep route conservative for this lightweight ASAP7 kit. The trackOpt flow can
# force post-route multi-cut via swapping and blow up DRC repair runtime.
routeDesign

saveDesign $data_dir/routeDesign.enc -tcon

# Additional step to fix route DRC
setNanoRouteMode -drouteStartIteration 0
setNanoRouteMode -drouteEndIteration $vars(drouteEndIteration)

detailRoute

set available_filler_cells {}
foreach filler_cell $vars(filler_cells) {
    if {[llength [dbGet head.libCells.name $filler_cell -e]]} {
        lappend available_filler_cells $filler_cell
    }
}
if {[llength $available_filler_cells]} {
    addFiller -cell $available_filler_cells -prefix $vars(coreFillerPrefix)
} else {
    puts "WARNING: no ASAP7 filler cells were found; skipping filler insertion"
}

saveDesign $data_dir/detailRoute.enc -tcon

checkPlace $vars(rpt_dir)/checkPlace.rpt

report_net -min_fanout 100 -output $vars(rpt_dir)/netFanout_list.rpt

verifyConnectivity -error 100000 -warning 500 -noSoftPGConnect -noAntenna -connectCellspecialPorts -report $vars(rpt_dir)/verifyConnectivity.rpt

verify_drc -limit 100000 -report $vars(rpt_dir)/verify_drc.rpt

check_timing -verbose > $vars(rpt_dir)/check_timing.rpt

reportDensityMap -threshold 0.5 > $vars(rpt_dir)/reportDensityMap.rpt

violationBrowserReport -no_display_false -report $vars(rpt_dir)/violationBrowser.rpt

timeDesign -postRoute -pathReports -prefix $vars(design) -expandedViews -outDir $vars(rpt_dir) -numPaths $vars(maxPath)
report_timing -check_type clock_period > $vars(rpt_dir)/min_period.rpt
set_global timing_aocv_analysis_mode separate_data_clock
timeDesign -hold -postRoute -prefix $vars(design) -expandedViews -outDir $vars(rpt_dir) -numPaths $vars(maxPath)
set_global timing_aocv_analysis_mode combine_launch_capture

report_area -detail > $vars(rpt_dir)/area.rpt
report_power -hierarchy all > $vars(rpt_dir)/power.rpt
report_timing -nworst 1 > $vars(rpt_dir)/timing.rpt

saveDesign -tcon $data_dir/route.enc -compress

saveNetlist $data_dir/latest.v.gz
defOut -floorplan -placement -netlist -routing $data_dir/latest.def.gz

exit 0
