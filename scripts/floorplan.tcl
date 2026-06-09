proc fp_dbget_first {query} {
    if {[catch {set values [dbGet $query -e]}]} {
        return ""
    }
    foreach value $values {
        if {$value ne "" && $value ne "0x0"} {
            return $value
        }
    }
    return ""
}

proc fp_collect_macro_ptrs {} {
    set ptrs {}
    foreach query {
        {top.insts.cell.baseClass block -p2}
        {top.insts.cell.baseClass BLOCK -p2}
    } {
        if {[catch {set query_ptrs [eval dbGet $query -e]}]} {
            continue
        }
        foreach ptr $query_ptrs {
            if {$ptr ne "" && $ptr ne "0x0"} {
                lappend ptrs $ptr
            }
        }
    }
    return [lsort -unique $ptrs]
}

proc fp_box_size {box} {
    if {[llength $box] == 1 && [llength [lindex $box 0]] == 4} {
        set box [lindex $box 0]
    }
    if {[llength $box] != 4} {
        return {}
    }
    set llx [lindex $box 0]
    set lly [lindex $box 1]
    set urx [lindex $box 2]
    set ury [lindex $box 3]
    if {![string is double -strict $llx] || ![string is double -strict $lly] ||
        ![string is double -strict $urx] || ![string is double -strict $ury]} {
        return {}
    }
    return [list [expr {$urx - $llx}] [expr {$ury - $lly}]]
}

proc fp_macro_size {inst_ptr} {
    foreach width_attr {cell.size_x cell.sizeX cell.width} {
        set width [fp_dbget_first ${inst_ptr}.${width_attr}]
        if {[string is double -strict $width] && $width > 0} {
            foreach height_attr {cell.size_y cell.sizeY cell.height} {
                set height [fp_dbget_first ${inst_ptr}.${height_attr}]
                if {[string is double -strict $height] && $height > 0} {
                    return [list $width $height]
                }
            }
        }
    }

    foreach box_attr {cell.box cell.bbox cell.boundary} {
        if {[catch {set box [dbGet ${inst_ptr}.${box_attr} -e]}]} {
            continue
        }
        set size [fp_box_size $box]
        if {[llength $size] == 2 && [lindex $size 0] > 0 && [lindex $size 1] > 0} {
            return $size
        }
    }

    set inst_name [fp_dbget_first ${inst_ptr}.name]
    error "could not determine hard macro size for instance '$inst_name'"
}

proc fp_macro_max_size {macro_ptrs} {
    set max_width 0.0
    set max_height 0.0
    foreach ptr $macro_ptrs {
        set size [fp_macro_size $ptr]
        set width [lindex $size 0]
        set height [lindex $size 1]
        if {$width > $max_width} {
            set max_width $width
        }
        if {$height > $max_height} {
            set max_height $height
        }
    }
    return [list $max_width $max_height]
}

proc fp_core_metrics {} {
    set llx [fp_dbget_first top.fPlan.coreBox_llx]
    set lly [fp_dbget_first top.fPlan.coreBox_lly]
    set urx [fp_dbget_first top.fPlan.coreBox_urx]
    set ury [fp_dbget_first top.fPlan.coreBox_ury]
    foreach value [list $llx $lly $urx $ury] {
        if {![string is double -strict $value]} {
            error "could not read current core box from Innovus DB"
        }
    }
    set width [expr {$urx - $llx}]
    set height [expr {$ury - $lly}]
    return [list $width $height [expr {$width * $height}]]
}

proc fp_floorplan_macro_aware {site utilization margin} {
    global vars

    set macro_ptrs [fp_collect_macro_ptrs]
    if {![llength $macro_ptrs]} {
        puts "INFO: no hard macros found; using square utilization floorplan"
        floorPlan -site $site -su 1 $utilization $margin $margin $margin $margin
        return
    }

    set max_size [fp_macro_max_size $macro_ptrs]
    set max_macro_width [lindex $max_size 0]
    set max_macro_height [lindex $max_size 1]
    set required_core_width [expr {$max_macro_width + 2*$vars(macro_halo) + 0.001}]
    set required_core_height [expr {$max_macro_height + 2*$vars(macro_halo) + 0.001}]

    puts "INFO: found [llength $macro_ptrs] hard macro(s) for floorplan sizing"
    puts [format "INFO: max macro size width=%.3f height=%.3f" $max_macro_width $max_macro_height]
    puts [format "INFO: required core size width>=%.3f height>=%.3f" $required_core_width $required_core_height]

    floorPlan -site $site -su 1 $utilization $margin $margin $margin $margin
    set base_metrics [fp_core_metrics]
    set base_core_width [lindex $base_metrics 0]
    set base_core_height [lindex $base_metrics 1]
    set base_core_area [lindex $base_metrics 2]
    puts [format "INFO: base core size width=%.3f height=%.3f area=%.3f" $base_core_width $base_core_height $base_core_area]

    if {$base_core_width >= $required_core_width && $base_core_height >= $required_core_height} {
        puts "INFO: base floorplan already fits the largest hard macro; no reshape needed"
        return
    }

    set min_area [expr {$required_core_width * $required_core_height}]
    if {$base_core_area < $min_area} {
        error [format "cannot reshape floorplan at constant area: base core area %.3f is smaller than required macro area %.3f" $base_core_area $min_area]
    }

    set min_width $required_core_width
    set max_width [expr {$base_core_area / $required_core_height}]
    set new_core_width $base_core_width
    if {$new_core_width < $min_width} {
        set new_core_width $min_width
    }
    if {$new_core_width > $max_width} {
        set new_core_width $max_width
    }
    set new_core_height [expr {$base_core_area / $new_core_width}]
    set new_die_width [expr {$new_core_width + 2*$margin}]
    set new_die_height [expr {$new_core_height + 2*$margin}]

    puts [format "INFO: reshaping core at constant area to width=%.3f height=%.3f area=%.3f" $new_core_width $new_core_height [expr {$new_core_width * $new_core_height}]]
    floorPlan -site $site -d $new_die_width $new_die_height $margin $margin $margin $margin

    set final_metrics [fp_core_metrics]
    puts [format "INFO: final snapped core size width=%.3f height=%.3f area=%.3f" [lindex $final_metrics 0] [lindex $final_metrics 1] [lindex $final_metrics 2]]
}
