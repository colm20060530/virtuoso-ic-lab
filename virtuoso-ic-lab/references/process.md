# 工艺迁移

probe 默认检查 Linux 用户主目录下 project_*/cds.lib 的直接 DEFINE 项。软链接可跟随，嵌套 INCLUDE、环境变量路径或不同命名须在 Library Manager 中确认。以下是工艺识别及验证工具候选，不代表七套后仿均已通过。

| 注册名 | 工艺 | 核对重点 |
|---|---|---|
| st02 | CSMC 0.5 µm | 先区分双层、三层及厚金属配置，核对 Calibre xRC |
| m1815_g2 | CSMC 0.18 µm | 核对电压器件与模型，重新定位实际规则，历史 LVS 报告不能作规则 |
| gpdk045 | GPDK 45 nm | 检查 Assura/PVS 与 Quantus 的 tech file、层映射和提取角 |
| smic13mmrf_1233 | SMIC 130 nm | 核对氧化层、金属堆叠、MIM 选项及 xRC 角 |
| smic18mmrf | SMIC 180 nm | 对齐 RF/mixed、LVS 与 RC 文件版本 |
| tsmc18rf | TSMC 180 nm | 可先查 nmos2v/pmos2v、rf018.scs 和相应 Calibre 规则 |
| tsmcN65 | TSMC 65 nm | 核对 nch/pch 与宏器件、总宽和单指宽、多层金属选项 |

每个工艺分别维护私有记录，包含根路径、库名、工艺版本、工作电压、模型文件和 section、器件名称及端口、CDF 字段与单位、最小网格、层用途、via 定义、CDL 映射、DRC/LVS/PEX runset、金属选项和 RC corner。禁止用同节点其他厂商的值补缺。

新工艺首次验证按反相器 → 共源级 → 差分对 → OTA 进行。先读单管 CDF，改变 nf、m 后保存重开，比较 netlist 中的 w/l、总宽和有效并联数。每种工艺独立记录 schematic check、Spectre、DRC、LVS、PEX、post 的证据。未执行项标为待测。
