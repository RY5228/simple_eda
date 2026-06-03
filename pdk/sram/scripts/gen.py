
import os
import m3, m4, metal4
from sram_config import *

if __name__ == '__main__':
    os.system("mkdir -p {} {} {}".format(lef_path, lib_path, db_path))
    if tech_name == 't28':
        m3.gen_lef_lib()
    elif tech_name == 'nangate45':
        metal4.gen_lef_lib()
    else:
        m4.gen_lef_lib()

