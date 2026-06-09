proc macroplan_collect_macro_names {} {
    set names {}

    foreach query {
        {top.insts.cell.baseClass block -p2}
        {top.insts.cell.baseClass BLOCK -p2}
    } {
        if {[catch {set ptrs [eval dbGet $query -e]}]} {
            continue
        }
        foreach ptr $ptrs {
            if {$ptr eq "" || $ptr eq "0x0"} {
                continue
            }
            if {[catch {set inst_name [dbGet $ptr.name -e]}]} {
                continue
            }
            foreach name $inst_name {
                if {$name ne "" && $name ne "0x0"} {
                    lappend names $name
                }
            }
        }
    }

    return [lsort -unique $names]
}

proc macroplan_instance_status {inst_name} {
    set ptrs [dbGet top.insts.name $inst_name -p -e]
    foreach ptr $ptrs {
        if {$ptr ne "" && $ptr ne "0x0"} {
            return [dbGet $ptr.pStatus -e]
        }
    }
    return unknown
}

proc macroplan_instance_box {inst_name} {
    set ptrs [dbGet top.insts.name $inst_name -p -e]
    foreach ptr $ptrs {
        if {$ptr ne "" && $ptr ne "0x0"} {
            return [dbGet $ptr.box -e]
        }
    }
    return {}
}

proc macroplan_core_box {} {
    return [list \
        [dbGet top.fPlan.coreBox_llx] \
        [dbGet top.fPlan.coreBox_lly] \
        [dbGet top.fPlan.coreBox_urx] \
        [dbGet top.fPlan.coreBox_ury]]
}

proc macroplan_normalize_box {box} {
    if {[llength $box] == 1 && [llength [lindex $box 0]] == 4} {
        return [lindex $box 0]
    }
    return $box
}

proc macroplan_box_is_inside_core {box core_box} {
    set box [macroplan_normalize_box $box]
    set core_box [macroplan_normalize_box $core_box]

    if {[llength $box] != 4 || [llength $core_box] != 4} {
        return 0
    }

    set llx [lindex $box 0]
    set lly [lindex $box 1]
    set urx [lindex $box 2]
    set ury [lindex $box 3]
    set core_llx [lindex $core_box 0]
    set core_lly [lindex $core_box 1]
    set core_urx [lindex $core_box 2]
    set core_ury [lindex $core_box 3]
    set eps 0.001

    if {$urx <= $llx || $ury <= $lly} {
        return 0
    }
    if {$llx < ($core_llx - $eps) || $lly < ($core_lly - $eps)} {
        return 0
    }
    if {$urx > ($core_urx + $eps) || $ury > ($core_ury + $eps)} {
        return 0
    }

    return 1
}

set macro_names [macroplan_collect_macro_names]
if {![llength $macro_names]} {
    puts "INFO: no hard macros found; skipping macro placement"
    return
}

puts "INFO: found [llength $macro_names] hard macro(s): $macro_names"

if {[catch {planDesign} plan_msg]} {
    error "planDesign failed while placing hard macros: $plan_msg"
}

set macro_names [macroplan_collect_macro_names]
set unplaced_macros {}
set invalid_macro_boxes {}
set core_box [macroplan_core_box]
foreach macro_name $macro_names {
    set pstatus [macroplan_instance_status $macro_name]
    if {$pstatus eq "unplaced" || $pstatus eq "unknown"} {
        lappend unplaced_macros $macro_name
    }
    set macro_box [macroplan_instance_box $macro_name]
    if {![macroplan_box_is_inside_core $macro_box $core_box]} {
        lappend invalid_macro_boxes "$macro_name=$macro_box"
    }
}

if {[llength $unplaced_macros]} {
    error "planDesign left hard macro(s) unplaced: $unplaced_macros"
}
if {[llength $invalid_macro_boxes]} {
    error "planDesign left hard macro(s) outside the core or with invalid boxes. core=$core_box macros=$invalid_macro_boxes"
}

setInstancePlacementStatus -name $macro_names -status fixed

foreach macro_name $macro_names {
    addHaloToBlock \
        $vars(macro_halo) $vars(macro_halo) \
        $vars(macro_halo) $vars(macro_halo) \
        $macro_name -snapToSite
}

puts "INFO: fixed hard macro(s) and added ${vars(macro_halo)}um halos: $macro_names"
