import math
import json
from lef_grid import lef_rect, snap_up_to_grid
from sram_config import *

def gen_LEF_1(depth, width, width_um, depth_um, start, lef_path):
    width_um = snap_up_to_grid(width_um)
    depth_um = snap_up_to_grid(depth_um)
    design_lef_filename = lef_path + "/SRAM1RW%sx%s_PVT_0P90V_125C" % (depth, width) + ".lef"
    lef_file = open(design_lef_filename, 'w', encoding = 'utf-8')

    lef_file.write("VERSION 5.6 ;\n")
    lef_file.write("BUSBITCHARS \"[]\" ;\n")
    lef_file.write("DIVIDERCHAR \"/\" ;\n")
    lef_file.write("\n")

    lef_file.write("MACRO SRAM1RW%sx%s\n" % (depth, width))
    lef_file.write("  CLASS BLOCK ;\n")
    lef_file.write("  ORIGIN 0 0 ;\n")
    lef_file.write("  FOREIGN SRAM1RW%sx%s 0 0 ;\n" % (depth, width))
    lef_file.write("  SIZE %.3f BY %.3f ;\n" % (width_um, depth_um))
    lef_file.write("  SYMMETRY X Y ;\n")
    lef_file.write("  SITE %s ;\n" % site_name)

    lef_file.write("  PIN VDD\n")
    lef_file.write("    DIRECTION INOUT ;\n")
    lef_file.write("    USE POWER ;\n")
    lef_file.write("    PORT \n")
    lef_file.write("      Layer metal4 ;\n")
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("    END \n")
    lef_file.write("  END VDD\n")

    lef_file.write("  PIN VSS\n")
    lef_file.write("    DIRECTION INOUT ;\n")
    lef_file.write("    USE GROUND ;\n")
    lef_file.write("    PORT \n")
    lef_file.write("      Layer metal4 ;\n")
    start -= 15 * step
    start += 2 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("    END \n")
    lef_file.write("  END VSS\n")

    lef_file.write("  PIN CE\n")
    lef_file.write("    DIRECTION INPUT ;\n")
    lef_file.write("    USE SIGNAL ;\n")
    lef_file.write("    PORT \n")
    lef_file.write("      Layer metal4 ;\n")
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write("    END \n")
    lef_file.write("  END CE\n")

    lef_file.write('  PIN WEB\n')
    lef_file.write('    DIRECTION INPUT ;\n')
    lef_file.write('    USE SIGNAL ;\n')
    lef_file.write('    PORT \n')
    lef_file.write('      Layer metal4 ;\n')
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write('    END \n')
    lef_file.write('  END WEB\n')

    lef_file.write('  PIN OEB\n')
    lef_file.write('    DIRECTION INPUT ;\n')
    lef_file.write('    USE SIGNAL ;\n')
    lef_file.write('    PORT \n')
    lef_file.write('      Layer metal4 ;\n')
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write('    END \n')
    lef_file.write('  END OEB\n')

    lef_file.write('  PIN CSB\n')
    lef_file.write('    DIRECTION INPUT ;\n')
    lef_file.write('    USE SIGNAL ;\n')
    lef_file.write('    PORT \n')
    lef_file.write('      Layer metal4 ;\n')
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write('    END \n')
    lef_file.write('  END CSB\n')

    for i in range(math.ceil(math.log2(int(depth)))):
        lef_file.write('  PIN A[{}]\n'.format(i))
        lef_file.write('    DIRECTION INPUT ;\n')
        lef_file.write('    USE SIGNAL ;\n')
        lef_file.write('    PORT\n')
        lef_file.write('    Layer metal4 ;\n')
        lef_file.write('      %s\n' % lef_rect(0.0, start, 4.0, start + step))
        start += 2 * step
        lef_file.write('    END\n')
        lef_file.write('  END A[{}]\n'.format(i))

    for i in range(int(width)):
        lef_file.write('  PIN I[{}]\n'.format(i))
        lef_file.write('    DIRECTION INPUT ;\n')
        lef_file.write('    USE SIGNAL ;\n')
        lef_file.write('    PORT\n')
        lef_file.write('    Layer metal4 ;\n')
        lef_file.write('      %s\n' % lef_rect(0.0, start, 4.0, start + step))
        start += 2 * step
        lef_file.write('    END\n')
        lef_file.write('  END I[{}]\n'.format(i))

    for i in range(int(width)):
        lef_file.write('  PIN O[{}]\n'.format(i))
        lef_file.write('    DIRECTION OUTPUT ;\n')
        lef_file.write('    USE SIGNAL ;\n')
        lef_file.write('    PORT\n')
        lef_file.write('    Layer metal4 ;\n')
        lef_file.write('      %s\n' % lef_rect(0.0, start, 4.0, start + step))
        start += 2 * step
        lef_file.write('    END\n')
        lef_file.write('  END O[{}]\n'.format(i))

    lef_file.write("  OBS \n")
    lef_file.write("    LAYER M1 ;\n")
    lef_file.write("      %s\n" % lef_rect(4.0, 0.0, width_um, depth_um))
    lef_file.write("    LAYER M2 ;\n")
    lef_file.write("      %s\n" % lef_rect(4.0, 0.0, width_um, depth_um))
    lef_file.write("    LAYER M3 ;\n")
    lef_file.write("      %s\n" % lef_rect(4.0, 0.0, width_um, depth_um))
    lef_file.write("  END \n")

    lef_file.write("END SRAM1RW%sx%s\n" % (depth, width))
    lef_file.write("\n")
    lef_file.write("END LIBRARY\n")

    if (start > depth_um):
        print("!!! Error !!! " + depth + " " + width + ", start = " + str(start) + ", depth = " + str(depth_um))

    lef_file.close()

def gen_LEF_2(depth, width, width_um, depth_um, start, lef_path):
    width_um = snap_up_to_grid(width_um)
    depth_um = snap_up_to_grid(depth_um)
    design_lef_filename = lef_path + "/SRAM2RW%sx%s_PVT_0P90V_125C" % (depth, width) + ".lef"
    lef_file = open(design_lef_filename, 'w', encoding = 'utf-8')

    lef_file.write("VERSION 5.6 ;\n")
    lef_file.write("BUSBITCHARS \"[]\" ;\n")
    lef_file.write("DIVIDERCHAR \"/\" ;\n")
    lef_file.write("\n")

    lef_file.write("MACRO SRAM2RW%sx%s\n" % (depth, width))
    lef_file.write("  CLASS BLOCK ;\n")
    lef_file.write("  ORIGIN 0 0 ;\n")
    lef_file.write("  FOREIGN SRAM2RW%sx%s 0 0 ;\n" % (depth, width))
    lef_file.write("  SIZE %.3f BY %.3f ;\n" % (width_um, depth_um))
    lef_file.write("  SYMMETRY X Y ;\n")
    lef_file.write("  SITE %s ;\n" % site_name)

    lef_file.write("  PIN VDD\n")
    lef_file.write("    DIRECTION INOUT ;\n")
    lef_file.write("    USE POWER ;\n")
    lef_file.write("    PORT \n")
    lef_file.write("      Layer metal4 ;\n")
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("    END \n")
    lef_file.write("  END VDD\n")

    lef_file.write("  PIN VSS\n")
    lef_file.write("    DIRECTION INOUT ;\n")
    lef_file.write("    USE GROUND ;\n")
    lef_file.write("    PORT \n")
    lef_file.write("      Layer metal4 ;\n")
    start -= 15 * step
    start += 2 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("        %s\n" % lef_rect(0.0, start, width_um, start + step))
    start += 3 * step
    lef_file.write("    END \n")
    lef_file.write("  END VSS\n")

    lef_file.write("  PIN CE\n")
    lef_file.write("    DIRECTION INPUT ;\n")
    lef_file.write("    USE SIGNAL ;\n")
    lef_file.write("    PORT \n")
    lef_file.write("      Layer metal4 ;\n")
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write("    END \n")
    lef_file.write("  END CE\n")

    lef_file.write('  PIN WEB\n')
    lef_file.write('    DIRECTION INPUT ;\n')
    lef_file.write('    USE SIGNAL ;\n')
    lef_file.write('    PORT \n')
    lef_file.write('      Layer metal4 ;\n')
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write('    END \n')
    lef_file.write('  END WEB\n')

    lef_file.write('  PIN OEB\n')
    lef_file.write('    DIRECTION INPUT ;\n')
    lef_file.write('    USE SIGNAL ;\n')
    lef_file.write('    PORT \n')
    lef_file.write('      Layer metal4 ;\n')
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write('    END \n')
    lef_file.write('  END OEB\n')

    lef_file.write('  PIN CSB\n')
    lef_file.write('    DIRECTION INPUT ;\n')
    lef_file.write('    USE SIGNAL ;\n')
    lef_file.write('    PORT \n')
    lef_file.write('      Layer metal4 ;\n')
    lef_file.write("        %s\n" % lef_rect(0.0, start, 4.0, start + step))
    start += 2 * step
    lef_file.write('    END \n')
    lef_file.write('  END CSB\n')

    for i in range(math.ceil(math.log2(int(depth)))):
        lef_file.write('  PIN AR[{}]\n'.format(i))
        lef_file.write('    DIRECTION INPUT ;\n')
        lef_file.write('    USE SIGNAL ;\n')
        lef_file.write('    PORT\n')
        lef_file.write('    Layer metal4 ;\n')
        lef_file.write('      %s\n' % lef_rect(0.0, start, 4.0, start + step))
        start += 2 * step
        lef_file.write('    END\n')
        lef_file.write('  END AR[{}]\n'.format(i))

    for i in range(math.ceil(math.log2(int(depth)))):
        lef_file.write('  PIN AW[{}]\n'.format(i))
        lef_file.write('    DIRECTION INPUT ;\n')
        lef_file.write('    USE SIGNAL ;\n')
        lef_file.write('    PORT\n')
        lef_file.write('    Layer metal4 ;\n')
        lef_file.write('      %s\n' % lef_rect(0.0, start, 4.0, start + step))
        start += 2 * step
        lef_file.write('    END\n')
        lef_file.write('  END AW[{}]\n'.format(i))

    for i in range(int(width)):
        lef_file.write('  PIN I[{}]\n'.format(i))
        lef_file.write('    DIRECTION INPUT ;\n')
        lef_file.write('    USE SIGNAL ;\n')
        lef_file.write('    PORT\n')
        lef_file.write('    Layer metal4 ;\n')
        lef_file.write('      %s\n' % lef_rect(0.0, start, 4.0, start + step))
        start += 2 * step
        lef_file.write('    END\n')
        lef_file.write('  END I[{}]\n'.format(i))

    for i in range(int(width)):
        lef_file.write('  PIN O[{}]\n'.format(i))
        lef_file.write('    DIRECTION OUTPUT ;\n')
        lef_file.write('    USE SIGNAL ;\n')
        lef_file.write('    PORT\n')
        lef_file.write('    Layer metal4 ;\n')
        lef_file.write('      %s\n' % lef_rect(0.0, start, 4.0, start + step))
        start += 2 * step
        lef_file.write('    END\n')
        lef_file.write('  END O[{}]\n'.format(i))

    lef_file.write("  OBS \n")
    lef_file.write("    LAYER M1 ;\n")
    lef_file.write("      %s\n" % lef_rect(4.0, 0.0, width_um, depth_um))
    lef_file.write("    LAYER M2 ;\n")
    lef_file.write("      %s\n" % lef_rect(4.0, 0.0, width_um, depth_um))
    lef_file.write("    LAYER M3 ;\n")
    lef_file.write("      %s\n" % lef_rect(4.0, 0.0, width_um, depth_um))
    lef_file.write("  END \n")

    lef_file.write("END SRAM2RW%sx%s\n" % (depth, width))
    lef_file.write("\n")
    lef_file.write("END LIBRARY\n")

    if (start > depth_um):
        print("!!! Error !!! " + depth + " " + width + ", start = " + str(start) + ", depth = " + str(depth_um))

    lef_file.close()

def gen_LIB_1(depth, width, cell_area, lib_path):
    design_lib_filename = lib_path + "/SRAM1RW%sx%s" % (depth, width) + "_PVT_0P90V_125C.lib"
    lib_file = open(design_lib_filename, 'w', encoding='utf-8')

    contents = '''library (SRAM1RW{depth}x{width}_PVT_0P90V_125C) {
    technology (cmos);
    date : "";
    comment : "Generated by gen.py";
    revision : 0;
    delay_model : table_lookup;
    simulation : true;
    capacitive_load_unit (1, ff);
    voltage_unit : "1V";
    current_unit : "1mA";
    time_unit : "1ps";
    pulling_resistance_unit : "1kohm";
    nom_process : 1;
    nom_temperature : 125;
    nom_voltage : 0.900000;
    voltage_map(VDD, 0.900000);
    voltage_map(VSS, 0.000000);
    operating_conditions("PVT_0P90V_125C" ) {
        process : 1;
        temperature : 125;
        voltage : 0.900000;
    }
    default_operating_conditions : PVT_0P90V_125C;
    lu_table_template (constraint_template_7x7) {
        variable_1 : related_pin_transition;
        variable_2 : constrained_pin_transition;
        index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
        index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
    }
    lu_table_template (delay_template_7x7) {
        variable_1 : input_net_transition;
        variable_2 : total_output_net_capacitance;
        index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
        index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
    }


    type (addr_bus_{log_depth_1}_to_0) {
        base_type : array ;
        data_type : bit ;
        bit_width : {log_depth} ;
        bit_from : {log_depth_1} ;
        bit_to : 0 ;
        downto : true ;
    }


    type (data_bus_{width_1}_to_0) {
        base_type : array ;
        data_type : bit ;
        bit_width : {width} ;
        bit_from : {width_1} ;
        bit_to : 0 ;
        downto : true ;
    }
    cell (SRAM1RW{depth}x{width}) {
        area : {cell_area};
        dont_use : true;
        dont_touch : true;
        is_macro_cell : true;

        pg_pin (VDD) {
            pg_type : primary_power;
            voltage_name : VDD;
        }

        pg_pin (VSS) {
            pg_type : primary_ground;
            voltage_name : VSS;
        }

        pin (CE) {
            direction : input;
            clock : true;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        pin (WEB) {
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        pin (OEB) {
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        pin (CSB) {
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        bus ( A ) {
            bus_type : addr_bus_{log_depth_1}_to_0;
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            timing () {
                related_pin : "CE";
                timing_type : setup_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
            }
            timing () {
                related_pin : "CE";
                timing_type : hold_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
            }

            pin ( A[{log_depth_1}:0] ) {
                related_power_pin : VDD;
                related_ground_pin : VSS;
            }
        }

        bus ( I ) {
            bus_type : data_bus_{width_1}_to_0;
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            timing () {
                related_pin : "CE";
                timing_type : setup_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
            }
            timing () {
                related_pin : "CE";
                timing_type : hold_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
            }

            pin ( I[{width_1}:0] ) {
                related_power_pin : VDD;
                related_ground_pin : VSS;
            }
        }

        bus ( O ) {
            bus_type : data_bus_{width_1}_to_0;
            direction : output;
            max_capacitance : 46.08;
            timing () {
                related_pin : "CE";
                timing_sense : non_unate;
                timing_type : rising_edge;
                cell_rise (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "159.4834, 164.9692, 170.6436, 176.5133, 182.5848, 188.8652, 195.3616", \\
                        "175.7066, 181.7504, 188.0021, 194.4688, 201.158, 208.0772, 215.2345", \\
                        "193.58, 200.2386, 207.1263, 214.2508, 221.6204, 229.2435, 237.1288", \\
                        "213.2716, 220.6076, 228.1958, 236.0451, 244.1644, 252.5629, 261.2504", \\
                        "234.9663, 243.0485, 251.4087, 260.0564, 269.0016, 278.2545, 287.8256", \\
                        "258.8679, 267.7722, 276.9828, 286.5102, 296.3653, 306.5594, 317.1042", \\
                        "285.2008, 295.0109, 305.1584, 315.655, 326.5126, 337.7437, 349.3611" \\
                    );
                }
                rise_transition (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "13.6582, 20.1305, 29.6698, 43.7296, 64.4521, 94.9944, 140.0101", \\
                        "13.7527, 20.2698, 29.8751, 44.0323, 64.8982, 95.6519, 140.9791", \\
                        "13.8479, 20.4101, 30.0819, 44.337, 65.3473, 96.3139, 141.9548", \\
                        "13.9437, 20.5513, 30.2901, 44.6439, 65.7996, 96.9804, 142.9372", \\
                        "14.0402, 20.6935, 30.4997, 44.9529, 66.255, 97.6516, 143.9265", \\
                        "14.1374, 20.8368, 30.7108, 45.264, 66.7135, 98.3275, 144.9226", \\
                        "14.2352, 20.981, 30.9234, 45.5772, 67.1752, 99.008, 145.9256" \\
                    );
                }
                cell_fall (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "159.4834, 164.9692, 170.6436, 176.5133, 182.5848, 188.8652, 195.3616", \\
                        "175.7066, 181.7504, 188.0021, 194.4688, 201.158, 208.0772, 215.2345", \\
                        "193.58, 200.2386, 207.1263, 214.2508, 221.6204, 229.2435, 237.1288", \\
                        "213.2716, 220.6076, 228.1958, 236.0451, 244.1644, 252.5629, 261.2504", \\
                        "234.9663, 243.0485, 251.4087, 260.0564, 269.0016, 278.2545, 287.8256", \\
                        "258.8679, 267.7722, 276.9828, 286.5102, 296.3653, 306.5594, 317.1042", \\
                        "285.2008, 295.0109, 305.1584, 315.655, 326.5126, 337.7437, 349.3611" \\
                    );
                }
                fall_transition (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "13.6582, 20.1305, 29.6698, 43.7296, 64.4521, 94.9944, 140.0101", \\
                        "13.7527, 20.2698, 29.8751, 44.0323, 64.8982, 95.6519, 140.9791", \\
                        "13.8479, 20.4101, 30.0819, 44.337, 65.3473, 96.3139, 141.9548", \\
                        "13.9437, 20.5513, 30.2901, 44.6439, 65.7996, 96.9804, 142.9372", \\
                        "14.0402, 20.6935, 30.4997, 44.9529, 66.255, 97.6516, 143.9265", \\
                        "14.1374, 20.8368, 30.7108, 45.264, 66.7135, 98.3275, 144.9226", \\
                        "14.2352, 20.981, 30.9234, 45.5772, 67.1752, 99.008, 145.9256" \\
                    );
                }
            }

            pin ( O[{width_1}:0] ) {
                related_power_pin : VDD;
                related_ground_pin : VSS;
            }
        }
    }

}'''

    log_depth = math.ceil(math.log2(int(depth)))
    log_depth_1 = log_depth - 1
    width_1 = int(width) - 1
    # print(depth)
    # print(log_depth)

    params_dict = {'{depth}' : str(depth),
        '{width}' : str(width),
        '{log_depth}' : str(log_depth),
        '{log_depth_1}' : str(log_depth_1),
        '{cell_area}' : "{:.6f}".format(cell_area),
        '{width_1}' : str(width_1)
    }

    for key in params_dict:
        # print(key, params_dict[key])
        contents = contents.replace(key, params_dict[key])

    lib_file.write(contents)

def gen_LIB_2(depth, width, cell_area, lib_path):
    design_lib_filename = lib_path + "/SRAM2RW%sx%s" % (depth, width) + "_PVT_0P90V_125C.lib"
    lib_file = open(design_lib_filename, 'w', encoding='utf-8')

    contents = '''library (SRAM2RW{depth}x{width}_PVT_0P90V_125C) {
    technology (cmos);
    date : "";
    comment : "Generated by gen.py";
    revision : 0;
    delay_model : table_lookup;
    simulation : true;
    capacitive_load_unit (1, ff);
    voltage_unit : "1V";
    current_unit : "1mA";
    time_unit : "1ps";
    pulling_resistance_unit : "1kohm";
    nom_process : 1;
    nom_temperature : 125;
    nom_voltage : 0.900000;
    voltage_map(VDD, 0.900000);
    voltage_map(VSS, 0.000000);
    operating_conditions("PVT_0P90V_125C" ) {
        process : 1;
        temperature : 125;
        voltage : 0.900000;
    }
    default_operating_conditions : PVT_0P90V_125C;
    lu_table_template (constraint_template_7x7) {
        variable_1 : related_pin_transition;
        variable_2 : constrained_pin_transition;
        index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
        index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
    }
    lu_table_template (delay_template_7x7) {
        variable_1 : input_net_transition;
        variable_2 : total_output_net_capacitance;
        index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
        index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
    }


    type (addr_bus_{log_depth_1}_to_0) {
        base_type : array ;
        data_type : bit ;
        bit_width : {log_depth} ;
        bit_from : {log_depth_1} ;
        bit_to : 0 ;
        downto : true ;
    }


    type (data_bus_{width_1}_to_0) {
        base_type : array ;
        data_type : bit ;
        bit_width : {width} ;
        bit_from : {width_1} ;
        bit_to : 0 ;
        downto : true ;
    }
    cell (SRAM2RW{depth}x{width}) {
        area : {cell_area};
        dont_use : true;
        dont_touch : true;
        is_macro_cell : true;

        pg_pin (VDD) {
            pg_type : primary_power;
            voltage_name : VDD;
        }

        pg_pin (VSS) {
            pg_type : primary_ground;
            voltage_name : VSS;
        }

        pin (CE) {
            direction : input;
            clock : true;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        pin (WEB) {
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        pin (OEB) {
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        pin (CSB) {
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            related_power_pin : VDD;
            related_ground_pin : VSS;
        }

        bus ( AR ) {
            bus_type : addr_bus_{log_depth_1}_to_0;
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            timing () {
                related_pin : "CE";
                timing_type : setup_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
            }
            timing () {
                related_pin : "CE";
                timing_type : hold_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
            }

            pin ( AR[{log_depth_1}:0] ) {
                related_power_pin : VDD;
                related_ground_pin : VSS;
            }
        }

        bus ( AW ) {
            bus_type : addr_bus_{log_depth_1}_to_0;
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            timing () {
                related_pin : "CE";
                timing_type : setup_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
            }
            timing () {
                related_pin : "CE";
                timing_type : hold_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
            }

            pin ( AW[{log_depth_1}:0] ) {
                related_power_pin : VDD;
                related_ground_pin : VSS;
            }
        }

        bus ( I ) {
            bus_type : data_bus_{width_1}_to_0;
            direction : input;
            capacitance : 13.062857142857142;
            max_transition : 320.0;
            timing () {
                related_pin : "CE";
                timing_type : setup_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "85.0545, 88.56, 92.2101, 96.0106, 99.9677, 104.088, 108.378", \\
                        "83.8717, 87.3285, 90.9278, 94.6755, 98.5776, 102.6405, 106.8709", \\
                        "82.7054, 86.1142, 89.6634, 93.3589, 97.2068, 101.2132, 105.3848", \\
                        "81.5553, 84.9167, 88.4166, 92.0607, 95.8551, 99.8058, 103.9193", \\
                        "80.4212, 83.7358, 87.1871, 90.7805, 94.5221, 98.4179, 102.4743", \\
                        "79.3029, 82.5714, 85.9746, 89.5181, 93.2077, 97.0493, 101.0493", \\
                        "78.2001, 81.4232, 84.7791, 88.2733, 91.9116, 95.6998, 99.6441" \\
                    );
                }
            }
            timing () {
                related_pin : "CE";
                timing_type : hold_rising;
                rise_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
                fall_constraint (constraint_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    values ( \\
                        "38.0494, 35.3697, 32.8787, 30.5631, 28.4107, 26.4098, 24.5498", \\
                        "41.9199, 38.9676, 36.2232, 33.6721, 31.3007, 29.0963, 27.0471", \\
                        "46.1842, 42.9315, 39.908, 37.0974, 34.4847, 32.056, 29.7984", \\
                        "50.8822, 47.2987, 43.9676, 40.871, 37.9926, 35.3169, 32.8296", \\
                        "56.0581, 52.1101, 48.4401, 45.0286, 41.8573, 38.9094, 36.1691", \\
                        "61.7605, 57.4109, 53.3676, 49.609, 46.1152, 42.8674, 39.8484", \\
                        "68.043, 63.2509, 58.7963, 54.6554, 50.8062, 47.228, 43.9019" \\
                    );
                }
            }

            pin ( I[{width_1}:0] ) {
                related_power_pin : VDD;
                related_ground_pin : VSS;
            }
        }

        bus ( O ) {
            bus_type : data_bus_{width_1}_to_0;
            direction : output;
            max_capacitance : 46.08;
            timing () {
                related_pin : "CE";
                timing_sense : non_unate;
                timing_type : rising_edge;
                cell_rise (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "159.4834, 164.9692, 170.6436, 176.5133, 182.5848, 188.8652, 195.3616", \\
                        "175.7066, 181.7504, 188.0021, 194.4688, 201.158, 208.0772, 215.2345", \\
                        "193.58, 200.2386, 207.1263, 214.2508, 221.6204, 229.2435, 237.1288", \\
                        "213.2716, 220.6076, 228.1958, 236.0451, 244.1644, 252.5629, 261.2504", \\
                        "234.9663, 243.0485, 251.4087, 260.0564, 269.0016, 278.2545, 287.8256", \\
                        "258.8679, 267.7722, 276.9828, 286.5102, 296.3653, 306.5594, 317.1042", \\
                        "285.2008, 295.0109, 305.1584, 315.655, 326.5126, 337.7437, 349.3611" \\
                    );
                }
                rise_transition (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "13.6582, 20.1305, 29.6698, 43.7296, 64.4521, 94.9944, 140.0101", \\
                        "13.7527, 20.2698, 29.8751, 44.0323, 64.8982, 95.6519, 140.9791", \\
                        "13.8479, 20.4101, 30.0819, 44.337, 65.3473, 96.3139, 141.9548", \\
                        "13.9437, 20.5513, 30.2901, 44.6439, 65.7996, 96.9804, 142.9372", \\
                        "14.0402, 20.6935, 30.4997, 44.9529, 66.255, 97.6516, 143.9265", \\
                        "14.1374, 20.8368, 30.7108, 45.264, 66.7135, 98.3275, 144.9226", \\
                        "14.2352, 20.981, 30.9234, 45.5772, 67.1752, 99.008, 145.9256" \\
                    );
                }
                cell_fall (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "159.4834, 164.9692, 170.6436, 176.5133, 182.5848, 188.8652, 195.3616", \\
                        "175.7066, 181.7504, 188.0021, 194.4688, 201.158, 208.0772, 215.2345", \\
                        "193.58, 200.2386, 207.1263, 214.2508, 221.6204, 229.2435, 237.1288", \\
                        "213.2716, 220.6076, 228.1958, 236.0451, 244.1644, 252.5629, 261.2504", \\
                        "234.9663, 243.0485, 251.4087, 260.0564, 269.0016, 278.2545, 287.8256", \\
                        "258.8679, 267.7722, 276.9828, 286.5102, 296.3653, 306.5594, 317.1042", \\
                        "285.2008, 295.0109, 305.1584, 315.655, 326.5126, 337.7437, 349.3611" \\
                    );
                }
                fall_transition (delay_template_7x7) {
                    index_1 ("5.0, 10.0, 20.0, 40.0, 80.0, 160.0, 320.0");
                    index_2 ("0.72, 1.44, 2.88, 5.76, 11.52, 23.04, 46.08");
                    values ( \\
                        "13.6582, 20.1305, 29.6698, 43.7296, 64.4521, 94.9944, 140.0101", \\
                        "13.7527, 20.2698, 29.8751, 44.0323, 64.8982, 95.6519, 140.9791", \\
                        "13.8479, 20.4101, 30.0819, 44.337, 65.3473, 96.3139, 141.9548", \\
                        "13.9437, 20.5513, 30.2901, 44.6439, 65.7996, 96.9804, 142.9372", \\
                        "14.0402, 20.6935, 30.4997, 44.9529, 66.255, 97.6516, 143.9265", \\
                        "14.1374, 20.8368, 30.7108, 45.264, 66.7135, 98.3275, 144.9226", \\
                        "14.2352, 20.981, 30.9234, 45.5772, 67.1752, 99.008, 145.9256" \\
                    );
                }
            }

            pin ( O[{width_1}:0] ) {
                related_power_pin : VDD;
                related_ground_pin : VSS;
            }
        }
    }

}'''

    log_depth = math.ceil(math.log2(int(depth)))
    log_depth_1 = log_depth - 1
    width_1 = int(width) - 1
    # print(depth)
    # print(log_depth)

    params_dict = {'{depth}' : str(depth),
        '{width}' : str(width),
        '{log_depth}' : str(log_depth),
        '{log_depth_1}' : str(log_depth_1),
        '{cell_area}' : "{:.6f}".format(cell_area),
        '{width_1}' : str(width_1)
    }

    for key in params_dict:
        # print(key, params_dict[key])
        contents = contents.replace(key, params_dict[key])

    lib_file.write(contents)

def gen_lef_lib():
    print("Generate LEF & LIB.")
    start = pin_offset
    for [depth, width, port] in json.load(open(json_load_path, 'r')):
        area = int(depth) * int(width)

        def control_aspect_ratio(depth, width, max_aspect_ratio):
            if (depth / width > max_aspect_ratio):
                return control_aspect_ratio(depth / 2, width * 2, max_aspect_ratio)
            else:
                return depth, width
        
        def upper_rounding(length, unit_length):
            num = int(length / unit_length) + 1
            return (num + 1) * unit_length

        if (port == '1'):
            depth_um = math.sqrt(area * bit_cell_area_sp * hw_ratio)
            depth_um = max(depth_um, step * 2 * (int(depth) * 2 + int(width) * 2 + additive_fator))
            width_um = area * bit_cell_area_sp / depth_um

            depth_um, width_um = control_aspect_ratio(depth_um, width_um, 5)

            # upper rounding
            depth_um = upper_rounding(depth_um, row_height)
            width_um = upper_rounding(width_um, site_width)
            depth_um = snap_up_to_grid(depth_um)
            width_um = snap_up_to_grid(width_um)
            cell_area = round(width_um, 3) * round(depth_um, 3)

            gen_LEF_1(depth, width, width_um, depth_um, start, lef_path)
            gen_LIB_1(depth, width, cell_area, lib_path)
        else:
            depth_um = math.sqrt(area * bit_cell_area_dp * hw_ratio)
            depth_um = max(depth_um, step * 2 * (int(depth) * 2 + int(width) * 2 + additive_fator))
            width_um = area * bit_cell_area_dp / depth_um

            depth_um, width_um = control_aspect_ratio(depth_um, width_um, 5)

            # upper rounding
            depth_um = upper_rounding(depth_um, row_height)
            width_um = upper_rounding(width_um, site_width)
            depth_um = snap_up_to_grid(depth_um)
            width_um = snap_up_to_grid(width_um)
            cell_area = round(width_um, 3) * round(depth_um, 3)

            gen_LEF_2(depth, width, width_um, depth_um, start, lef_path)
            gen_LIB_2(depth, width, cell_area, lib_path)
