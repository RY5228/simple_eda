import os
from sram_config import *

os.system('mkdir -p {}'.format(db_path))

for design in os.listdir(lib_path):
    sramlib_filename = lib_path + '/' + design
    sram_name = design.strip('.lib')
    sramdb_filename = db_path + '/' + sram_name + '.db'
    command = "export SRAMLIBIN={} SRAMLIBNAME={} SRAMLIBOUT={}; lc_shell -f ./scripts/conv_db.tcl -batch".format(sramlib_filename, sram_name, sramdb_filename)
    print(command)
    os.system('{}'.format(command))

