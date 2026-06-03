create_library_set -name $vars(library_set) \
    -timing $vars(lib)
create_rc_corner -name $vars(rc_corner) \
    -temperature $vars(temp) \
    -qrc_tech $vars(qrc_tech_file)
create_timing_condition -name $vars(library_set).cond \
    -library_sets [list $vars(library_set)]
create_delay_corner -name $vars(library_set).$vars(rc_corner) \
    -timing_condition $vars(library_set).cond \
    -rc_corner $vars(rc_corner)
if { [info exists vars(step)] && $vars(step) == "syn" } {
    create_constraint_mode -name func \
        -sdc_files [list $vars(scripts)/constraint.sdc]
} else {
    create_constraint_mode -name func \
        -sdc_files [list $vars(data)/syn/constraint.sdc]
}
create_analysis_view -name func.$vars(library_set).$vars(rc_corner) \
    -constraint_mode func \
    -delay_corner $vars(library_set).$vars(rc_corner)
set_analysis_view -setup func.$vars(library_set).$vars(rc_corner) \
    -hold func.$vars(library_set).$vars(rc_corner)
