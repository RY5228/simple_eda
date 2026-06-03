import json
import os
import re

configs = []

path = "/home/xjiang/rtl_designs/nvdla_others/hw_large/outdir/nv_large/vmod/rams/fpga/model"
dir_list = os.listdir(path)
# print(dir_list)
for f in dir_list:
    if (f.endswith('.v')):
        words = f.split('_')
        name = words[2]
        shape = words[3]
        sizes = re.findall('\d+', shape)
        item = [sizes[0], sizes[1], "2"]
        configs.append(item)
        print(name, sizes[0], sizes[1])

configs = [
    ['4', '46', '2'],
    ['4', '52', '2'],
    ['4', '53', '2'],
    ['4', '69', '2'],
    ['4', '70', '2'],
    ['4', '80', '2'],
    ['8', '53', '2'],
    ['8', '54', '2'],
    ['8', '72', '2'],
    ['8', '89', '2'],
    ['8', '93', '2'],
    ['8', '103', '2'],
    ['8', '115', '2'],
    ['16', '80', '2'],
    ['256', '32', '2'],
    ['64', '19', '1'],
    ['64', '512', '1'],
    ['256', '19', '1'],
    ['256', '512', '1'],
    ['1024', '32', '1'],
    ['256', '196', '1'],
    ['256', '84', '1'],
    ['1024', '64', '1'],
    ['128', '16', '1'],
    ['512', '22', '1'],
    ['512', '44', '1'],
    ['256', '59', '1'],
    ['256', '23', '1'],
    ['256', '54', '1'],
    ['256', '52', '1'],
    ['256', '7', '1']
]



json_save_path = './config/openc910-1.json'
json_file = open(json_save_path, 'w')
json.dump(configs, json_file)

# json_read_file = open(json_save_path, 'r')
# print(json.load(json_read_file))

# json_contents = []
# for config in configs:
#     json_item = {
#         'depth'         : config[0],
#         'data_width'    : config[1],
#         'port_number'   : config[2]
#     }
#     json_contents.append(json_item)
# json.dump(json_contents, json_file, indent=4)



