---
name: virtuoso-ic-lab
description: Cadence Virtuoso IC618 analog IC design and verification. Use for 原理图、symbol、ADE L、Spectre 前仿真、版图、DRC/LVS、PEX、后仿真、PSF 波形与实验报告. Covers seven PDK discovery profiles and SSH workflows. Excludes React Virtuoso and OpenLink.
---

# Virtuoso 模拟集成电路实验

以用户的电路、指标、工艺角和交付要求为准。先定位现有工程，再选择任务对应的阶段。只要求复跑时沿用现有 schematic 和测试图。先读 references/process.md，画图、仿真和报告再读 references/lab.md，版图与后仿读 references/physical.md。

1. 通过已有 SSH 别名访问设计机，首选非交互命令。运行 scripts/iclab.py probe，确认 cds.lib、设计库、技术库和工具。只读核查可用 PowerShell 命令 `Get-Content -Raw scripts/iclab.py | ssh HOST 'python3 - probe'`。HOST 换成用户配置的别名，进入技能目录后执行。不要将 PDK、版图、许可证或主机凭据送到第三方。
2. 先列出要修改的 cell/view 与运行目录。新设计库关联目标工艺。调整已有图时保留原版，在副本验证后按要求更新。保持原工作目录启动，勿覆盖其他实验的默认 psf。
3. 原理图与版图用本机安装的 Cadence SKILL 或已配置的 SkillBridge。以实际 PCell/CDF、引脚和当前版本函数为准。先验证一个器件再扩展。没有桥接时用 CIW 加载审阅过的 .il 或在独立目录用 virtuoso -nograph -restore，批处理脚本需自行退出。
4. 通过 Check and Save、网表和实际运行日志核对。保存一次运行的工艺角、激励、输入网表、日志、PSF、指标、工具版本和时间。禁止把生成了脚本、找到可执行文件或旧截图当成本次成功。
5. 区分已运行、复读既有数据、仅提供方法、尚未验证。报告只写有证据的实验结果，复跑说明独立交付。用户只要求设计或前仿时不擅自扩展为物理签核。

## 命令速查

以下在技能目录运行。工具输出 SKILL 或 OCEAN 文本，不自动修改数据库。没有安装 Python 桥也可用。

- `python3 scripts/iclab.py inspect LIB CELL --view schematic` 输出只读 CIW 检查脚本。查看端口、器件、位置与已生成的 instTerm，空列表不代表连通性通过。
- `python3 scripts/iclab.py ac /absolute/psf out --vin vin` 输出单条 AC 波形的 OCEAN 脚本。差分单位激励用 `ac /absolute/psf outp --minus outn`。在独立 ocean -nograph 进程执行，脚本最后会退出，不要粘贴到正在使用的 CIW。
- `python3 scripts/iclab.py compare pre.csv post.csv` 读取 hz,db 两列，按对数频率插值首次下降交点。首点须处于低频平台，null 表示未找到，不得记作零。扫参族需分开导出。
