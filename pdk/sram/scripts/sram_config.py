import os

step                = float(os.environ.get('STEP'))
bit_cell_area_sp    = float(os.environ.get('BIT_CELL_AREA_SP')) # 1 PORT
bit_cell_area_dp    = float(os.environ.get('BIT_CELL_AREA_DP')) # 2 PORT
hw_ratio            = int(os.environ.get('HW_RATIO'))
macro_width_unit    = int(os.environ.get('MACRO_WIDTH_UNIT'))
macro_height_unit   = int(os.environ.get('MACRO_HEIGHT_UNIT'))
additive_fator      = int(os.environ.get('ADDITIVE_FACTOR'))
row_height          = float(os.environ.get('ROW_HEIGHT'))
site_width          = float(os.environ.get('SITE_WIDTH'))
pin_offset          = float(os.environ.get('PIN_OFFSET'))

design_name         = os.environ.get('DESIGN_NAME')
tech_name           = os.environ.get('TECH_NAME')
site_name           = os.environ.get('SITE_NAME')
result_dir          = os.environ.get('RESULT_DIR')
json_load_path      = os.environ.get('DESIGN_JSON')

lef_path = result_dir + "/" + tech_name + "/" + design_name + "/lef"
lib_path = result_dir + "/" + tech_name + "/" + design_name + "/lib"
db_path = result_dir + "/" + tech_name + "/" + design_name + "/db"
