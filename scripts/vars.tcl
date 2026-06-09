global env
global vars

set vars(design) $env(DESIGN)
set vars(topcell) $env(TOPCELL)

set vars(root)            $env(ROOT)
set vars(scripts)         $env(SCRIPTS)
set vars(data)            $env(DATA)
set vars(reports)         $env(REPORTS)
set vars(rtl)             $env(RTL_DIR)
set vars(pdk)             $env(PDK_DIR)
set vars(tech)            $env(TECH)
set vars(clk_name)        $env(CLK_NAME)
set vars(clk_port_name)   $env(CLK_PORT_NAME)
set vars(clk_period_ps)   $env(CLK_PERIOD_PS)
set vars(cores)           $env(MAX_THREADS)

set vars(rtl_sv) [glob -nocomplain -d $vars(rtl) *.sv]
set vars(rtl_v) [glob -nocomplain -d $vars(rtl) *.v]

set vars(tech_lef)    [glob -d $vars(pdk)/$vars(tech)/techlef_misc *.lef]
set vars(stdcell_lib) [glob -d $vars(pdk)/$vars(tech)/lib *.lib]
set vars(stdcell_lef) [glob -d $vars(pdk)/$vars(tech)/lef *.lef]
set vars(sram_lib)    [glob -d $vars(pdk)/sram/results/$vars(tech)/$vars(design)/lib *.lib]
set vars(sram_lef)    [glob -d $vars(pdk)/sram/results/$vars(tech)/$vars(design)/lef *.lef]
set vars(lib)         [concat $vars(stdcell_lib) $vars(sram_lib)]
set vars(lef)         [concat $vars(tech_lef) $vars(stdcell_lef) $vars(sram_lef)]
set vars(qrc_tech_file) $vars(pdk)/$vars(tech)/qrc/qrcTechFile_typ03_unscaledV02

set vars(library_set) tt_25
set vars(rc_corner) typical_25
set vars(temp) 25

set vars(dont_use_list) {ICGx*DC* DECAP* FILLER* TAPCELL* AND4x1* SDFLx1* SDFLx2* SDFLx3* AO21x1* XOR2x2* OAI31xp33* OAI221xp5* AOI211xp5* OAI322xp33* OR2x6* A2O1A1O1Ixp25* XNOR2x1* OAI32xp33* FAx1* OAI21x1* OAI31xp67* OAI33xp33* AO21x2* AOI32xp33*}

set vars(syn_generic_effort) high
set vars(syn_map_effort) high
set vars(syn_opt_effort) high

set vars(power_nets) VDD
set vars(ground_nets) VSS
set vars(power_pin) VDD
set vars(ground_pin) VSS

set vars(max_routing_layer) M9
set vars(min_routing_layer) M2

set vars(fp_ring_width) 0.544
set vars(fp_ring_space) 0.096
set vars(fp_ring_offset) 0.096

set vars(pg_stripe_width) 0.08
set vars(pg_stripe_spacing) 0.19
set vars(pg_stripe_pitch) 4.32
set vars(pg_stripe_offset) 2.092
set vars(pg_stripe_y_offset) 1.932

set vars(macro_halo) 0.5

set vars(site) asap7sc7p5t
set vars(place_size) $vars(site)
set vars(utilization) $env(UTIL)
set vars(maxFanOut) 32
set vars(maxTransition) 320
set vars(input_transition) 0.08
set vars(input_transition_clk) 0.06
set vars(maxLength) 150

set vars(welltap_cell)     TAPCELL_ASAP7_75t_R
set vars(welltap_distance) 3.240

set vars(power_plan) normal

set vars(maxPath) 5000

set vars(left_ports) {counter_in* reset}
set vars(top_ports) {clk}
set vars(right_ports) {counter_out* mem_out*}
set vars(bottom_ports) {}

set vars(ccopt_buf_cells) {BUFx2_ASAP7_75t_R BUFx3_ASAP7_75t_R BUFx4_ASAP7_75t_R BUFx4f_ASAP7_75t_R BUFx5_ASAP7_75t_R BUFx6f_ASAP7_75t_R BUFx8_ASAP7_75t_R BUFx10_ASAP7_75t_R BUFx12_ASAP7_75t_R BUFx12f_ASAP7_75t_R BUFx16f_ASAP7_75t_R BUFx24_ASAP7_75t_R}
set vars(ccopt_inv_cells) {INVx1_ASAP7_75t_R INVx2_ASAP7_75t_R INVx3_ASAP7_75t_R INVx4_ASAP7_75t_R INVx5_ASAP7_75t_R INVx6_ASAP7_75t_R INVx8_ASAP7_75t_R INVx11_ASAP7_75t_R INVx13_ASAP7_75t_R CKINVDCx5p33_ASAP7_75t_R CKINVDCx6p67_ASAP7_75t_R CKINVDCx8_ASAP7_75t_R CKINVDCx9p33_ASAP7_75t_R CKINVDCx10_ASAP7_75t_R CKINVDCx11_ASAP7_75t_R CKINVDCx12_ASAP7_75t_R CKINVDCx14_ASAP7_75t_R CKINVDCx16_ASAP7_75t_R CKINVDCx20_ASAP7_75t_R}
set vars(ccopt_icg_cells) {ICGx1_ASAP7_75t_R ICGx2_ASAP7_75t_R ICGx3_ASAP7_75t_R ICGx4_ASAP7_75t_R ICGx5_ASAP7_75t_R}
set vars(ccopt_logic_cells) {}

set vars(antenna_diode) {}

set vars(drouteEndIteration) default
set vars(SIAware) true
set vars(postRouteHoldFixCell) {}
set vars(decap_cells) {DECAPx10_ASAP7_75t_R DECAPx6_ASAP7_75t_R DECAPx4_ASAP7_75t_R DECAPx2_ASAP7_75t_R DECAPx2b_ASAP7_75t_R DECAPx1_ASAP7_75t_R}
set vars(decapCellMaxDensity) 1.0
set vars(decapFillerPrefix) DECAP
set vars(filler_cells) {FILLER_ASAP7_75t_R FILLERxp5_ASAP7_75t_R}
set vars(coreFillerPrefix) FILLER
