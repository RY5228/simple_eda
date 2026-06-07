source $env(SCRIPTS)/vars.tcl

set vars(step) init

setDistributeHost -local
setMultiCpuUsage -localCpu $vars(cores)

set data_dir $vars(data)/$vars(step)
set vars(data_dir) $data_dir
exec mkdir -p $data_dir

set rpt_dir $vars(reports)/$vars(step)
set vars(rpt_dir) $rpt_dir
exec mkdir -p $rpt_dir

setDesignMode -process 7 -node N7
setNanoRouteMode -dbProcessNode N7

set init_pwr_net   $vars(power_nets)
set init_gnd_net   $vars(ground_nets)
set init_verilog   $vars(data)/syn/$vars(topcell).v
set init_mmmc_file $vars(scripts)/mmmc.tcl
set init_mmmc_version 2
set init_lef_file  $vars(lef)
set init_top_cell  $vars(topcell)

init_design

setDesignMode -topRoutingLayer $vars(max_routing_layer) -bottomRoutingLayer $vars(min_routing_layer)

saveDesign $data_dir/init_design.enc

# setPlaceMode -place_detail_use_no_diffusion_one_site_filler true

# setFPlanMode -rowSiteWidth even -rowSiteHeight even

floorPlan -site $vars(site) -su 1 $vars(utilization) 1 1 1 1

set welltap_lib_cells [dbGet head.libCells.name $vars(welltap_cell) -e]
if {[llength $welltap_lib_cells]} {
    addWellTap -cell $vars(welltap_cell) \
        -cellInterval [expr 4*$vars(welltap_distance)] \
        -checkerBoard \
        -prefix WELLTAP \
        -avoidAbutment \
        -siteOffset 3
    verifyWellTap -cell $vars(welltap_cell) \
        -rule $vars(welltap_distance) \
        -avoidAbutment \
        -siteOffset 3 \
        -report $vars(rpt_dir)/verifyWellTap.rpt
} else {
    puts "WARNING: welltap cell $vars(welltap_cell) was not found; skipping welltap insertion"
}

globalNetConnect $vars(power_nets) -type pgpin -pin $vars(power_pin) -all -verbose -instanceBasename *
globalNetConnect $vars(ground_nets) -type pgpin -pin $vars(ground_pin) -all -verbose -instanceBasename *
if {[info exists vars(base_power_pin)]} {
    globalNetConnect $vars(power_nets) -type pgpin -pin $vars(base_power_pin) -all -verbose -instanceBasename *
}
if {[info exists vars(base_ground_pin)]} {
    globalNetConnect $vars(ground_nets) -type pgpin -pin $vars(base_ground_pin) -all -verbose -instanceBasename *
}
globalNetConnect $vars(power_nets) -type tiehi -all -verbose -instanceBasename *
globalNetConnect $vars(ground_nets) -type tielo -all -verbose -instanceBasename *
applyGlobalNets

defOut -floorplan $data_dir/floorplan.def

set powerplan_file $vars(scripts)/powerplan.tcl
if {[file exists $powerplan_file]} {
    source $powerplan_file
} else {
    puts "INFO: $powerplan_file was not found; skipping optional power plan"
}

setDontUse * false
foreach pattern $vars(dont_use_list) {
    set lib_cells [dbGet head.libCells.name $pattern -e]
    foreach lib_cell $lib_cells {
        if {[llength [dbGet head.libCells.name $lib_cell -e]]} {
            setDontUse $lib_cell true
        }
    }
}

checkDesign -danglingNet -netlist -physicalLibrary -timingLibrary -noHtml -outfile $vars(rpt_dir)/checkDesign.rpt
check_timing -verbose > $vars(rpt_dir)/check_timing.rpt
checkNetlist -includeSubModule -outfile $vars(rpt_dir)/checkNetlist.rpt
timeDesign -preplace -prefix preplace -outDir $vars(rpt_dir) -numPaths $vars(maxPath)
redirect -tee $vars(rpt_dir)/analysis_view.rpt {report_analysis_view}

set file [open "$vars(rpt_dir)/area.rpt" w]
puts $file "Area: [dbGet top.fPlan.area]"
close $file

saveDesign $data_dir/init.enc -compress

exit 0
