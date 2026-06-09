set cellheight 0.270

# now we are going to add the core ring using M6/M7
setAddRingMode -ring_target default \
    -extend_over_row 0 \
    -ignore_rows 0 \
    -avoid_short 0 \
    -skip_crossing_trunks none \
    -stacked_via_top_layer Pad \
    -stacked_via_bottom_layer M1 \
    -via_using_exact_crossover_size 1 \
    -orthogonal_only true \
    -skip_via_on_pin {  standardcell } \
    -skip_via_on_wire_shape {  noshape }

addRing -nets {VDD VSS} \
    -type core_rings \
    -follow core \
    -layer {top M6 bottom M6 left M7 right M7} \
    -width $vars(fp_ring_width) \
    -spacing $vars(fp_ring_space) \
    -offset $vars(fp_ring_offset) \
    -center 0 \
    -threshold 0 \
    -jog_distance 0 \
    -snap_wire_center_to_grid Grid

# add block rings around SRAM hard macros using M4/M5
set macro_ring_width 0.024
set macro_ring_spacing 0.048
set macro_ring_offset 0.00

addRing -nets {VDD VSS} \
    -type block_rings \
    -around each_block \
    -layer {top M4 bottom M4 left M5 right M5} \
    -width $macro_ring_width \
    -spacing $macro_ring_spacing \
    -offset $macro_ring_offset \
    -center 0 \
    -threshold 0 \
    -jog_distance 0 \
    -snap_wire_center_to_grid Grid

# now we are going to add M2 follow rails. on top of every standard cell row. we need to add VSS and VDD separately because the number of rows is not always odd. it is possible you need one extra stripe of VDD, but not VSS.
addStripe -skip_via_on_wire_shape blockring \
    -direction horizontal \
    -set_to_set_distance [expr 2*$cellheight] \
    -skip_via_on_pin Standardcell \
    -stacked_via_top_layer  M3 \
    -layer M2 \
    -width 0.018 \
    -nets {VDD} \
    -stacked_via_bottom_layer M1 \
    -start_from bottom \
    -snap_wire_center_to_grid None \
    -start_offset -0.011 \
    -stop_offset -0.011

addStripe -skip_via_on_wire_shape blockring \
    -direction horizontal \
    -set_to_set_distance [expr 2*$cellheight] \
    -skip_via_on_pin Standardcell \
    -stacked_via_top_layer  M3 \
    -layer M2 \
    -width 0.018 \
    -nets {VSS} \
    -stacked_via_bottom_layer M1 \
    -start_from bottom \
    -snap_wire_center_to_grid None \
    -start_offset [expr $cellheight -0.011] \
    -stop_offset -0.011

# now we are going to add vertical M3 stripes. the metal stack is very restrictive, it is not easy to use other metals because of assumptions made with respect to V2 and V1. 
set m3pwrwidth 0.234
set m3pwrspacing 0.090
set m3pwrset2setdist    3.240

# looks like this   |0.234|0.090|0.234|long space... repeat pattern 
# if the last vertical M3 stripe is too close to the edge of the core, it can create a DRC violation. this stripe can be deleted manually.

addStripe -skip_via_on_wire_shape Noshape \
    -set_to_set_distance $m3pwrset2setdist \
    -skip_via_on_pin Standardcell \
    -stacked_via_top_layer M4 \
    -spacing $m3pwrspacing \
    -xleft_offset 0.090 \
    -layer M3 \
    -width $m3pwrwidth \
    -nets {VDD VSS} \
    -stacked_via_bottom_layer M2 \
    -start_from left \
    -snap_wire_center_to_grid Grid

# now we are going to add horizontal M4 stripes. the metal stack is very restrictive, it is not easy to use other metals because of assumptions made with respect to V2 and V1. 
set m4pwrwidth 0.216
set m4pwrspacing 0.216
set m4pwrset2setdist 5.4

# looks like this   |0.216|0.216|0.216|long space... repeat pattern 
addStripe  -skip_via_on_wire_shape Noshape \
    -direction horizontal \
    -set_to_set_distance $m4pwrset2setdist \
    -skip_via_on_pin Standardcell \
    -stacked_via_top_layer M5 \
    -spacing $m4pwrspacing \
    -layer M4 \
    -width $m4pwrwidth \
    -nets {VDD VSS} \
    -stacked_via_bottom_layer M3 \
    -start_from bottom \
    -snap_wire_center_to_grid Grid

# add conservative vertical M5 stripes on the ASAP7 M5 grid
set m5pwrwidth 0.216
# set m5pwrspacing 0.216
set m5pwrspacing 0.108
set m5pwrset2setdist 3.240
# set m5pwrset2setdist 5.184

addStripe  -skip_via_on_wire_shape Noshape \
    -direction vertical \
    -set_to_set_distance $m5pwrset2setdist \
    -skip_via_on_pin Standardcell \
    -stacked_via_top_layer M6 \
    -spacing $m5pwrspacing \
    -xleft_offset 0.090 \
    -layer M5 \
    -width $m5pwrwidth \
    -nets {VDD VSS} \
    -stacked_via_bottom_layer M4 \
    -start_from left \
    -snap_wire_center_to_grid Grid

setSrouteMode -reset
setSrouteMode -viaConnectToShape { noshape }
sroute -connect { corePin } \
    -layerChangeRange { M1 M2 } \
    -deleteExistingRoutes \
    -allowJogging 0 \
    -crossoverViaLayerRange { M1 M2 } \
    -nets { VDD VSS } \
    -allowLayerChange 0 \
    -targetViaLayerRange { M1 M2 }

sroute -connect { blockPin } \
    -nets {VDD VSS} \
    -blockPin all \
    -blockPinTarget {nearestTarget} \
    -allowJogging 0 \
    -allowLayerChange 0 \
    -layerChangeRange {M4 M5} \
    -targetViaLayerRange {M4 M5} \
    -crossoverViaLayerRange {M4 M5}

# sroute -connect { blockPin } \
#     -layerChangeRange { M1 M2 } \
#     -deleteExistingRoutes \
#     -allowJogging 0 \
#     -crossoverViaLayerRange { M1 M2 } \
#     -nets { VDD VSS } \
#     -allowLayerChange 0 \
#     -targetViaLayerRange { M1 M2 }

editPowerVia -add_vias 1 -orthogonal_only 0 -bottom_layer M1 -top_layer M2
editPowerVia -add_vias 1 -orthogonal_only 0 -bottom_layer M2 -top_layer M3
editPowerVia -add_vias 1 -orthogonal_only 0 -bottom_layer M3 -top_layer M4
editPowerVia -add_vias 1 -orthogonal_only 0 -bottom_layer M4 -top_layer M5
editPowerVia -add_vias 1 -orthogonal_only 0 -bottom_layer M5 -top_layer M6
editPowerVia -add_vias 1 -orthogonal_only 0 -bottom_layer M6 -top_layer M7
colorizePowerMesh

verify_drc
# verifyConnectivity -error 100000 -warning 500 -noSoftPGConnect -noAntenna -connectCellspecialPorts -report $vars(rpt_dir)/verifyConnectivity.rpt
