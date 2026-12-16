# MMY-TwoWheelRobot

一台用于学习电机控制、自平衡、ROS 2 和边端 AI 的双轮轮足机器人。当前可以下载 **V1.2 迷你主板、可拆式 IMU 子板** 的嘉立创 EDA 专业版工程，并试用独立的 OLED 表情示例。

**当前进度**　两块 PCB 已完成布线与铺铜，设计检查通过。尚未打样和带电验证。仓库暂未提供可运行的平衡控制固件或 ROS 2 节点。

[下载可编辑工程](hardware/pcb/mini-replica/MMY-TwoWheelRobot/MMY-TwoWheelRobot.epro2) · [装配与不焊清单](hardware/pcb/mini-replica/MMY-TwoWheelRobot/ASSEMBLY.md) · [完整 BOM](hardware/pcb/mini-replica/MMY-TwoWheelRobot/BOM-V1.2.csv) · [接口与接线](hardware/pcb/mini-replica/MMY-TwoWheelRobot/PINOUT.md)

| 01 主板正面 | 01 主板背面 | 02 IMU 正面 |
|:---:|:---:|:---:|
| ![主板正面](hardware/pcb/mini-replica/MMY-TwoWheelRobot/01-Main-top.png) | ![主板背面与 J1](hardware/pcb/mini-replica/MMY-TwoWheelRobot/01-Main-bottom.png) | ![IMU 子板](hardware/pcb/mini-replica/MMY-TwoWheelRobot/02-IMU-top.png) |
| 56 × 65 mm · 四层 | J1 为 3.3 V 四线 OLED 座 | 15.621 × 20.320 mm · 双层 |

三张装配图的缩放比例不同。图中红叉包含手工接线孔，请按装配清单判断。

## 从哪里开始

1. **看硬件**　用嘉立创 EDA 专业版打开工程，选择 Board 01 与 02。03 至 05 用于版本对照。先读[硬件说明](hardware/pcb/mini-replica/MMY-TwoWheelRobot/README.md)。
2. **挑装配版本**　按 OLED 是否自带上拉选 BOM 列。主板 H2 只能选择一路舵机电源。搭配本主板时，IMU 子板 R7 必须留空。
3. **试屏幕**　[Arduino 示例](firmware/MMY_OLED_Demo/README.md)在运行状态与眨眼表情间切换，使用 GPIO47、48，保留两个硬件 I²C 控制器给编码器。
4. **看后续设计**　[中号 V2 方案](docs/方案企划.md)记录电机与功率级选型、PC 端 ROS 2 和机载视觉计划。V2 的选型仍在讨论，不能直接套用 V1.2 的采购表。

## 仓库导航

| 路径 | 内容 |
|---|---|
| [硬件工程](hardware/pcb/mini-replica/MMY-TwoWheelRobot/) | 合并工程、装配图、接线表、物料及检查结果 |
| [固件](firmware/MMY_OLED_Demo/) | SSD1306 独立示例，尚未编译和上机验证 |
| [开发记录](docs/AGENT_HANDOFF.md) | 版本边界、验证方法与下一步 |
| [检查脚本](tools/check_hardware.py) | 校验工程包、装配配置、相对链接和保存的检查记录 |
| `ros2_ws/src/`、`simulation/`、`hardware/cad/` | 为后续 ROS 2、仿真和机械设计预留 |

## 来源与许可

V1.2 根据国炫学长公开的[迷你轮足机器人](https://gitee.com/hu-guo-xuan/mini-wheel-foot-robot)图纸和尺寸资料重新绘制，加入可拆式 IMU 的配套设计与 OLED 接口。原作者的 [MIT 许可与版权声明](hardware/pcb/mini-replica/MMY-TwoWheelRobot/LICENSE-upstream.txt)随硬件资料保留。V2 还参考了[电机版轮足](https://gitee.com/hu-guo-xuan/electric-version-wheel-foot)。本仓库新增内容的许可尚未单独指定。
