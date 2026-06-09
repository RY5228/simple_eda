# simple_eda

这是一个小型 RTL-to-route 示例工程，使用 ASAP7 工艺库，前端综合由 Genus 完成，后端初始化、布局、CTS、布线由 Innovus 完成。示例 RTL 位于 `rtl/example.sv`，默认顶层为 `example_top`。

## 运行流程

第一次运行前，如果 RTL 中实例化了 SRAM macro，先生成对应的 SRAM `.lef`、`.lib` 和 `.db`：

```bash
make -C pdk/sram all TECH=asap7 DESIGN=example
```

然后在仓库根目录运行完整主流程：

```bash
make all
```

`make all` 会依次执行：

```text
setup -> syn -> init -> place -> cts -> route
```

也可以按阶段单独运行：

```bash
make syn
make init
make place
make cts
make route
```

主要输出目录：

- `data/`：各阶段保存的网表、约束和 Innovus design checkpoint。
- `reports/`：各阶段 PPA、timing、DRC、connectivity 等报告。
- `log/`：Genus/Innovus 日志。
- `make/`：make 阶段戳文件。

清理命令：

```bash
make clean_pr  # 清理 init/place/cts/route 等后端结果
make clean     # 清理 data/reports/log/make
```

## 切换 RTL

切换设计时，通常需要改三类内容。

第一，把新的 RTL 文件放到 `rtl/` 目录。流程会自动读取 `rtl/` 下的所有 `.sv` 和 `.v`：

```tcl
set vars(rtl_sv) [glob -nocomplain -d $vars(rtl) *.sv]
set vars(rtl_v)  [glob -nocomplain -d $vars(rtl) *.v]
```

第二，修改顶层 `Makefile` 里的设计名、顶层模块和时钟配置：

```makefile
design_name := example
topcell := example_top

clk_name := clk
clk_port_name := clk
clk_period_ps := 1000
util := 0.10
```

- `design_name` 用来匹配 SRAM 结果目录：`pdk/sram/results/<TECH>/<DESIGN>/...`
- `topcell` 必须和 RTL 顶层 module 名一致。
- `clk_period_ps` 是时钟周期，单位是 ps；`1000` 表示 1 ns。
- `util` 是 floorplan 使用的 core utilization，会影响 core 面积、macro 摆放空间、拥塞和最终 PPA。

`util` 也可以在命令行覆盖：

```bash
make clean_pr
make all util=0.20
```

修改 `util` 后至少需要重新运行 `init/place/cts/route`。通常建议先 `make clean_pr`，再用新的 `util` 重新跑主流程。

第三，如果新顶层的端口名发生变化，更新 `scripts/vars.tcl` 里的端口摆放规则：

```tcl
set vars(left_ports) {counter_in* reset}
set vars(top_ports) {clk}
set vars(right_ports) {counter_out* mem_out*}
set vars(bottom_ports) {}
```

这些变量用于 Innovus floorplan 阶段的 IO 约束。端口名不匹配时，布局布线仍可能继续，但 IO 位置可能不是你想要的。

## 生成 RTL 使用的 SRAM

SRAM 配置文件位于：

```text
pdk/sram/config/design/<DESIGN>.json
```

默认示例是：

```json
[["16", "64", "1"], ["64", "16", "2"]]
```

每一项格式为：

```text
[depth, width, n_port]
```

- `depth`：SRAM 深度。
- `width`：SRAM 数据宽度。
- `n_port`：端口类型，`1` 生成单端口 macro，`2` 生成双端口 macro。

命名规则：

- `["16", "64", "1"]` 生成 `SRAM1RW16x64`
- `["64", "16", "2"]` 生成 `SRAM2RW64x16`

RTL 中实例化的 macro 名必须和生成的 SRAM 名一致。例如 `rtl/example.sv` 中实例化了：

```systemverilog
SRAM1RW16x64 u_data_buf (...);
SRAM2RW64x16 u_scratch (...);
```

生成命令：

```bash
make -C pdk/sram all TECH=asap7 DESIGN=example
```

生成结果会放在：

```text
pdk/sram/results/asap7/example/lef/
pdk/sram/results/asap7/example/lib/
pdk/sram/results/asap7/example/db/
```

主流程会在 `scripts/vars.tcl` 中自动读取当前 `DESIGN` 对应的 SRAM `.lef` 和 `.lib`：

```tcl
set vars(sram_lib) [glob -d $vars(pdk)/sram/results/$vars(tech)/$vars(design)/lib *.lib]
set vars(sram_lef) [glob -d $vars(pdk)/sram/results/$vars(tech)/$vars(design)/lef *.lef]
```

因此切换设计时，要保证：

1. `Makefile` 中的 `design_name` 和 SRAM 配置文件名一致。
2. `pdk/sram/config/design/<DESIGN>.json` 包含 RTL 实例化的所有 SRAM。
3. 已经重新运行 `make -C pdk/sram all TECH=asap7 DESIGN=<DESIGN>`。

## 查看 PPA

综合后的快速 PPA 在：

```text
reports/syn/area.rpt
reports/syn/power.rpt
reports/syn/timing.rpt
reports/syn/qor.rpt
```

布线后的最终 PPA 在：

```text
reports/route/area.rpt
reports/route/power.rpt
reports/route/timing.rpt
```

一般以 `reports/route/` 为准。

### Area

查看：

```bash
less reports/route/area.rpt
```

重点看表头中的：

- `Total Area`：总面积。
- `Macro`：SRAM 等 hard macro 面积。
- `Combinational`、`Flop`、`Buffer`、`Inverter`：标准单元面积拆分。

### Power

查看：

```bash
less reports/route/power.rpt
```

重点搜索：

```text
Total Internal Power
Total Switching Power
Total Leakage Power
Total Power
```

下面的 group/hierarchy 表可以继续看 clock、macro、memory 或各层级功耗占比。

### Performance

查看：

```bash
less reports/route/timing.rpt
```

重点看：

```text
Slack Time
```

- `Slack Time > 0`：当前路径满足时序。
- `Slack Time < 0`：当前路径违反时序。

如果只想快速看综合阶段 QoR 汇总：

```bash
less reports/syn/qor.rpt
```

这里会同时列出综合后的 timing、instance count 和 area 汇总。
