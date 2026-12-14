# Virtuoso IC Lab

面向 Codex 与 Claude Code 的中文 Cadence Virtuoso 模拟 IC 实验技能包。适合 IC6.1.8、Spectre、OCEAN 和通过 SSH 连接的 Linux 设计机。

## 安装

克隆仓库后，将 **virtuoso-ic-lab 子目录**复制到 ~/.codex/skills/ 或 ~/.claude/skills/，重启客户端。不要把整个仓库当作技能目录。已有同名技能时先比较差异。

在 Codex 中输入「使用 $virtuoso-ic-lab 检查现有共源级测试图，核对偏置并比较前后仿带宽」。Claude Code 可用 /virtuoso-ic-lab。

## 能力边界

| 内容 | 实现 |
|---|---|
| 七种 PDK | 直接 DEFINE 探测与工艺迁移清单，已在一套 CentOS 7 环境验证目录识别 |
| 原理图、符号与版图 | 绘图规范、只读实例和端口检查脚本生成、版图操作指引 |
| Spectre | ADE L 复跑方法及 OCEAN AC 指标脚本生成，已测试已有差分 PSF |
| DRC、LVS、PEX | 工具选择与结果核对步骤，需要用户提供匹配的规则、许可证和 runset |
| 前后仿 | CSV 对比工具，未在七种工艺逐一完成全流程签核 |

不含自动布线器、商业工具、工艺文件或模型。Python 3.6+，无第三方运行依赖。脚本输出只保存在本地，probe 的结果可能包含私有路径，请勿提交。

在仓库根目录运行：

```bash
python3 -B tests.py
python3 virtuoso-ic-lab/scripts/iclab.py --help
python3 virtuoso-ic-lab/scripts/iclab.py probe
python3 virtuoso-ic-lab/scripts/iclab.py inspect demo amp
python3 virtuoso-ic-lab/scripts/iclab.py ac /work/run/psf outp --minus outn
python3 virtuoso-ic-lab/scripts/iclab.py compare pre.csv post.csv
```

inspect 的输出供 Virtuoso CIW 使用。ac 输出供独立 OCEAN 进程使用，末尾含 exit()。compare 的输入是同一测试条件下的 hz,db 两列 CSV，频率严格递增。更多内容见 [技能入口](virtuoso-ic-lab/SKILL.md)。

## 方法参考与可选工具

原创合编工作流程，未捆绑或复制以下项目的源码、技能文件、二进制或数据。外部项目遵循各自许可，不是运行依赖。

- [SkillBridge](https://github.com/unihd-cag/skillbridge) 与 [Virtuoso Skills](https://github.com/QizhongYao/virtuoso-skills) — 可选 Python 桥接与工作区查询
- [AnalogPilot](https://github.com/GuoJiacheng0402/analog-pilot) — 远程实验及两阶段寄生验证
- [EDA-AI-COOKBOOK](https://github.com/CATEular/EDA-AI-COOKBOOK) — IC618 原理图与仿真经验
- [PANDA](https://github.com/PKU-IDEA/PANDA) 与 [Aspice](https://github.com/JonathanLiu1401/Aspice) — 模拟设计与物理反馈
- [Cadence Virtuoso Skill](https://github.com/Markoshenouda/cadence-virtuoso-skill) — OTA 拓扑与 CDF 核查

MIT License。非 Cadence 或晶圆厂官方项目。
