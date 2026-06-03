source $env(SCRIPTS)/vars.tcl
# -------------------------------------------------------------
# Global synthesis settings
# -------------------------------------------------------------
set_db max_cpus_per_server $vars(cores)

set vars(step) syn

set data_dir $vars(data)/$vars(step)
set vars(data_dir) $data_dir
exec mkdir -p $data_dir
set rpt_dir $vars(reports)/$vars(step)
exec mkdir -p $rpt_dir

# -------------------------------------------------------------
# Read library files
# -------------------------------------------------------------
read_mmmc $vars(scripts)/mmmc.tcl
read_physical -lef $vars(lef)

# -------------------------------------------------------------
# Read verilog design files
# -------------------------------------------------------------
read_hdl -sv [concat $vars(rtl_sv) $vars(rtl_v)]
elaborate $vars(topcell)
init_design -top $vars(topcell)
check_design -unresolved

# -------------------------------------------------------------
# Set retime modules
# -------------------------------------------------------------
# set retime_modules [split $::env(RETIME_MODULES) " "]
# foreach retime_module $retime_modules {
#     if { $retime_module ne "" } {
#         set_db module:${top_module}/${retime_module} .retime true
#     }
# }

# -------------------------------------------------------------
# Set dont use cells
# -------------------------------------------------------------
foreach dont_use_cell $vars(dont_use_list) {
    if { $dont_use_cell ne "" } {
        set cell [get_db lib_cells */$dont_use_cell]
        if { $cell ne "" } {
            set_dont_use $cell
        } else {
            puts "WARNING: cell $dont_use_cell was not found for set_dont_use"
        }
    }
}

# -------------------------------------------------------------
# Synthesize the design to target library
# -------------------------------------------------------------
set_db syn_generic_effort $vars(syn_generic_effort)
syn_generic

set_db syn_map_effort $vars(syn_map_effort)
syn_map

set_db syn_opt_effort $vars(syn_opt_effort)
syn_opt

# -------------------------------------------------------------
# Write out data
# -------------------------------------------------------------
write_hdl -mapped > $data_dir/$vars(topcell).v
write_sdf > $data_dir/$vars(topcell).sdf
write_sdc -view func.$vars(library_set).$vars(rc_corner) > $data_dir/constraint.sdc

# -------------------------------------------------------------
# Generate reports
# -------------------------------------------------------------
report_timing > $rpt_dir/timing.rpt
report_power -by_hierarchy -levels all > $rpt_dir/power.rpt
report_area > $rpt_dir/area.rpt
report_design_rules > $rpt_dir/drc.rpt
report_qor > $rpt_dir/qor.rpt

exit 0
