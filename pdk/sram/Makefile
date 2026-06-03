
# TECH
TECH ?= asap7
DESIGN ?= example
# nvdla-large
export DESIGN_JSON = ./config/design/$(DESIGN).json
PDK_CONFIG = ./config/pdk/$(TECH)/config.mk
include $(PDK_CONFIG)

gen_srams: 
	@echo "Generate SRAM lib."
	python ./scripts/gen.py

conv_db:
	@echo "Convert lib to db."
	python ./scripts/conv_db.py
	rm -rf lc_command.* lc_output.*

all:
	$(MAKE) gen_srams
	$(MAKE) conv_db

