VPATH := make
TCLSH := tclsh
GNS := genus
INVS := innovus
ARGS := -overwrite -abort_on_error -batch -no_gui

design_name := example
topcell := example_top

log_dir := log
scripts_dir := scripts
data_dir := data
reports_dir := reports
rtl_dir := rtl
pdk_dir := pdk
tech := asap7
clk_name := clk
clk_port_name := clk
clk_period_ps := 1000

max_threads := 8

.PHONY: all
all := setup syn init place cts route postroute

export ROOT := $(CURDIR)
export DESIGN := $(design_name)
export TOPCELL := $(topcell)
export LOG := $(ROOT)/$(log_dir)
export SCRIPTS := $(ROOT)/$(scripts_dir)
export DATA := $(ROOT)/$(data_dir)
export REPORTS := $(ROOT)/$(reports_dir)
export RTL_DIR := $(ROOT)/$(rtl_dir)
export PDK_DIR := $(ROOT)/$(pdk_dir)
export TECH := $(tech)
export CLK_NAME := $(clk_name)
export CLK_PORT_NAME := $(clk_port_name)
export CLK_PERIOD_PS := $(clk_period_ps)

export MAX_THREADS := $(max_threads)

setup: 
	mkdir -p $(DATA) $(REPORTS) $(VPATH) $(LOG)

syn: $(SCRIPTS)/syn.tcl setup
	$(GNS) -files $< -log $(LOG)/syn.log $(ARGS)
	@touch $(VPATH)/$@

init: $(SCRIPTS)/init.tcl setup
	$(INVS) -files $< -log $(LOG)/init.log $(ARGS)
	@touch $(VPATH)/$@

place: $(SCRIPTS)/place.tcl setup
	$(INVS) -files $< -log $(LOG)/place.log $(ARGS)
	@touch $(VPATH)/$@

cts: $(SCRIPTS)/cts.tcl setup
	$(INVS) -files $< -log $(LOG)/cts.log $(ARGS)
	@touch $(VPATH)/$@

route: $(SCRIPTS)/route.tcl setup
	$(INVS) -files $< -log $(LOG)/route.log $(ARGS)
	@touch $(VPATH)/$@

postroute: $(SCRIPTS)/postroute.tcl setup
	$(INVS) -files $< -log $(LOG)/postroute.log $(ARGS)
	@touch $(VPATH)/$@

clean:
	rm -rf $(DATA) $(REPORTS) $(VPATH) $(LOG)

clean_pr:
	rm -rf $(DATA)/init $(DATA)/place $(DATA)/cts $(DATA)/route $(DATA)/postroute $(DATA)/pex
	rm -rf $(REPORTS)/init $(REPORTS)/place $(REPORTS)/cts $(REPORTS)/route $(REPORTS)/postroute $(REPORTS)/pex
	rm -rf $(LOG)/init* $(LOG)/place* $(LOG)/cts* $(LOG)/route* $(LOG)/postroute* $(LOG)/pex*
	rm -rf $(VPATH)/init $(VPATH)/place $(VPATH)/cts $(VPATH)/route $(VPATH)/postroute $(VPATH)/pex

.PHONY: clean clean_pr

test: setup
	$(INVS) -log $(LOG)/test.log -overwrite
