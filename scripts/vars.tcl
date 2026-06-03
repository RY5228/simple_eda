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
set vars(qrc_tech_file) $vars(pdk)/$vars(tech)/qrc/qrcTechFile_typ03_scaled4xV06

set vars(library_set) tt_25
set vars(rc_corner) typical_25
set vars(temp) 25

set vars(dont_use_list) "ICGx*DC* CK* DECAP* FILLER* TAPCELL* AND4x1* SDFLx2* AO21x1* XOR2x2* OAI31xp33* OAI221xp5* SDFLx3* SDFLx1* AOI211xp5* OAI322xp33* OR2x6* A2O1A1O1Ixp25* XNOR2x1* OAI32xp33* FAx1* OAI21x1* OAI31xp67* OAI33xp33* AO21x2* AOI32xp33*"

set vars(syn_generic_effort) high
set vars(syn_map_effort) high
set vars(syn_opt_effort) high

set vars(power_nets) VDD
set vars(ground_nets) VSS
set vars(power_pin) VDD
set vars(ground_pin) VSS

set vars(max_routing_layer) M8
set vars(min_routing_layer) M2

