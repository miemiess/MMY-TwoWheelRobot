# MMY-TwoWheelRobot

一台面向校园背包搬运的模块化轮足机器人。先让一台双轮足机器人站稳、行驶并跟随行人，再把两台机器人拼成四轮足平台，测试它能否在坡道和减速带上保持背包平稳。

**[V2.1 方案企划](docs/方案企划.md)** · [选型与负载预算](hardware/bom/选型与负载预算表_待定.md) · [通信协议草案](docs/protocol/README.md) · **[V1.2 硬件与装配](hardware/pcb/mini-replica/MMY-TwoWheelRobot/README.md)**

| 版本 | 当前进度 | 可以从这里开始 |
|---|---|---|
| **V2.1 模块化轮足** | Phase 0，核算重量、扭矩与成本，器件型号待定 | 阅读企划，填写负载预算，讨论上下位机和双机接口 |
| **V1.2 迷你验证板** | 主板与 IMU 子板已完成电路设计、布线和设计检查，尚未打样 | 下载可编辑工程，核对 BOM，查看 OLED 独立示例 |

## V2.1 研发路线

**双机合体的目标载重为 3–5 kg，仍需样机验证。** 目前仓库提供方案、接口草案和 V1.2 硬件资料，平衡控制固件、ROS 2 节点和跟随算法尚在规划中。

| 阶段 | 要验证的问题 | 验收目标 |
|---|---|---|
| **0 · 当前** | 单台需要多大的电机、执行器和电池？ | 核算单体与合体载荷，选定器件，明确通信字段和测试条件 |
| 1 · 单体双轮足 | 两个轮子能否在不同腿高下稳定行驶？ | 验证双轮 FOC、IMU 姿态估计、自平衡和遥控接管 |
| 2 · 电脑端 ROS 2 | 如何把行驶指令发给机器人并观察状态？ | 验证 100 Hz 遥测、RViz2 姿态显示、速度控制与轻载跟随 |
| 3 · 双机四轮足 | 搭载背包后如何同步两台机器人？ | 将 ROS 2 迁到机载计算板，验证双机协同、载物平台调平与跟随 |

### 控制分工

下位机负责电机电流环、姿态估计、平衡和腿部控制。ROS 2 先在电脑上运行，负责发送速度与腿高指令、记录传感器数据和可视化。后续计划迁移到香橙派等机载计算板，结合 UWB 与视觉做跟随和避障。

| V2.1 文档 | 重点内容 |
|---|---|
| [方案企划](docs/方案企划.md) | 两种机械形态、开发阶段、候选器件和下一版 PCB 预留接口 |
| [选型与负载预算表](hardware/bom/选型与负载预算表_待定.md) | 单机与双机的重量上限、轮径、扭矩校核和单价记录 |
| [通信协议草案](docs/protocol/README.md) | 串口与无线链路、遥测、控制指令、心跳和双机编号 |
| [SUTD 资助与立项思路](docs/SUTD资助与立项思路.md) | 研究资助、原型试点、加工资源与计划提交的实验材料 |
| [开发交接](docs/AGENT_HANDOFF.md) | 已有资产、工具约定与下一步工作 |

## V1.2 硬件下载

[嘉立创 EDA 专业版工程](hardware/pcb/mini-replica/MMY-TwoWheelRobot/MMY-TwoWheelRobot.epro2) · [装配与不焊清单](hardware/pcb/mini-replica/MMY-TwoWheelRobot/ASSEMBLY.md) · [接口针序](hardware/pcb/mini-replica/MMY-TwoWheelRobot/PINOUT.md) · [设计检查记录](hardware/pcb/mini-replica/MMY-TwoWheelRobot/checks.json)

| 01 主板正面 | 01 主板背面 | 02 IMU 子板正面 |
|:---:|:---:|:---:|
| ![ESP32-S3 双路驱动主板正面](hardware/pcb/mini-replica/MMY-TwoWheelRobot/01-Main-top.png) | ![主板背面 OLED 接口与上拉预留焊盘](hardware/pcb/mini-replica/MMY-TwoWheelRobot/01-Main-bottom.png) | ![ICM-42688-P 子板正面](hardware/pcb/mini-replica/MMY-TwoWheelRobot/02-IMU-top.png) |
| 56 × 65 mm，四层 | J1 为 3.3 V 四线 OLED 接口 | 15.621 × 20.320 mm，双层 |

工程内选 **01 主板、02 IMU 子板**，03 至 05 用于历史对照。上图缩放比例不同。V1.2 的物料仅适用于迷你验证板。

- **默认装配**　[主板 BOM，100 件](hardware/pcb/mini-replica/MMY-TwoWheelRobot/BOM-01-Main.csv) · [IMU BOM，17 件](hardware/pcb/mini-replica/MMY-TwoWheelRobot/BOM-02-IMU.csv)
- **选配与补焊**　[完整逐位号 BOM](hardware/pcb/mini-replica/MMY-TwoWheelRobot/BOM-V1.2.csv) · [OLED 和 IMU 增量 BOM](hardware/pcb/mini-replica/MMY-TwoWheelRobot/BOM-IMU-and-OLED.csv)
- **屏幕调试**　[SSD1306 运行状态和眨眼示例](firmware/MMY_OLED_Demo/README.md)使用 GPIO47、48，尚未编译或上机验证。

**装配提醒**　主板 R31、R32 默认不焊，保留焊盘。屏幕无上拉时各补装 4.7 kΩ。配套使用时，IMU 子板 R7 留空，主板 R7 必须装。主板 H2 一次只能选择一路舵机电源。

## 本地检查

在仓库根目录用 Python 3.9 或更高版本运行以下命令。

```sh
python tools/check_hardware.py
```

脚本检查工程包校验值、已保存的 DRC 记录、各装配方案数量和本地文档链接。修改电路后仍需在嘉立创 EDA 中重新执行设计检查。

## 来源与许可

V1.2 根据国炫学长公开的[迷你轮足机器人](https://gitee.com/hu-guo-xuan/mini-wheel-foot-robot)图纸与尺寸资料重新绘制，保留[上游 MIT 许可和版权声明](hardware/pcb/mini-replica/MMY-TwoWheelRobot/LICENSE-upstream.txt)。V2.1 另参考了[电机版轮足](https://gitee.com/hu-guo-xuan/electric-version-wheel-foot)、[StackForce](https://gitee.com/StackForce/bipedal_wheeled_robo) 和 [MuShibo](https://github.com/MuShibo/Micro-Wheeled_leg-Robot)。本仓库新增内容的许可尚未单独指定。
