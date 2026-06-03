# SRAM Design Generator

A tool for generating and configuring SRAM macros for different technology nodes.

## Overview
This tool automates the generation of SRAM macros with configurable parameters for different technology nodes. It supports multiple PDKs (Process Design Kits) and provides flexibility in SRAM configuration.

## Features
- Support for multiple technology nodes (ASAP7, 28nm, etc.)
- Configurable SRAM parameters
- Automatic macro generation
- Library to database conversion
- Row height and site width alignment
- Customizable pin placement

## Directory Structure
```
.
├── config/           # Configuration files
├──── design/         # Configuration jsons for specific designs: [[depth, width, n_port], ...], n_port should be 1 or 2
├──── pdk/            # Configuration files for different PDKs
├── results/          # Generated SRAM macros and reports
└── scripts/          # Generation and conversion scripts
```

## Usage

### Generate SRAM Macros
```bash
# Generate SRAM macros for specific technology and design
make gen_srams TECH=<tech_node> DESIGN=<design_name>

# Example for 28nm technology
make gen_srams TECH=s14 DESIGN=openc910-1
```

### Convert Library to Database
```bash
# Convert generated library to database format
make conv_db TECH=<tech_node> DESIGN=<design_name>

# Example
make conv_db TECH=s14 DESIGN=openc910-1
```

## Technology Parameters

### ASAP7
- Row Height: 0.270 μm
- Site Width: 0.054 μm
- Step Size: 0.048 μm
- Bit Cell Area (1P): 0.046 μm²
- Bit Cell Area (2P): 0.090 μm²
- Height/Width Ratio: 2
- Pin Offset: 0.003 μm

### 14nm (s14)
- Row Height: 0.576 μm
- Site Width: 0.090 μm
- Step Size: 0.040 μm
- Bit Cell Area (1P): 0.092 μm²
- Bit Cell Area (2P): 0.180 μm²
- Height/Width Ratio: 2
- Pin Layer: M3
- Pin Offset: 0.320 μm

### 28nm (master branch)
- Row Height: 0.700 μm
- Site Width: 0.135 μm
- Step Size: 0.045 μm
- Bit Cell Area (1P): 0.120 μm²
- Bit Cell Area (2P): 0.240 μm²
- Height/Width Ratio: 2.2
- Pin Layer: M3
- Pin Offset: 0.350 μm
- Power Supply: 0.9V
- Temperature Range: -40°C to 125°C
- Operating Frequency: up to 1.2GHz

## Design Rules
1. All macros must align with ROW height
2. All macros must align with site width
3. Pin placement follows technology-specific guidelines

## Contributing
Please refer to the contribution guidelines for details on our code of conduct and the process for submitting pull requests.

## License
[Add appropriate license information]


