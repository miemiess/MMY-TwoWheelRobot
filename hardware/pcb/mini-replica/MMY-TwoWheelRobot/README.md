# MMY-TwoWheelRobot · V1.2 硬件

[工程文件](MMY-TwoWheelRobot.epro2) · **[装配与不焊清单](ASSEMBLY.md)** · [端子定义](PINOUT.md) · [完整 BOM](BOM-V1.2.csv) · [增量 BOM](BOM-IMU-and-OLED.csv) · [检查记录](checks.json)

使用嘉立创 EDA 专业版打开 `MMY-TwoWheelRobot.epro2`。本次导出环境为 4.1.128，工程含 5 个 Board、28 页原理图。打样只选择 **01 主板和 02 子板**，分别导出各自的生产文件。

| Board | 用途 | 原理图 | PCB |
|---|---|---|---|
| 01 Main OLED V1.2 | ESP32-S3 双电机主板 | 9 页，主控在第 2 页，OLED 在第 9 页 | 56 × 65 mm，4 层 |
| 02 IMU ICM42688P V1.2 | SPI 惯性测量子板 | 1 页 | 15.621 × 20.320 mm，2 层 |
| 03 Archive Main V1.1 | 上一版主板 | 8 页 | 历史对照 |
| 04 Archive Main V1.0 | 早期复刻主板 | 8 页 | 历史对照 |
| 05 Reference V1.0 | 公开图纸图像 | 2 页 | 空白占位，不出板 |

## 先决定怎么装

默认装配可直接使用 [01 主板 BOM](BOM-01-Main.csv) 与 [02 子板 BOM](BOM-02-IMU.csv)。主板默认装配数量由 102 件改为 100 件，PCB 仍有 110 个位号，布局布线未改。

- **01 的 R19、R26、D3、D4** 默认不焊。**02 的 R7** 搭配本主板时禁止焊接。01 的 R7 必须按表装配。
- **01 的 U1、U5、SW1、H2** 是镀通接线孔。电池输入、外接开关和舵机供电请看[手工接线说明](ASSEMBLY.md)。
- **01 的 R31、R32** 默认不焊，保留背面 0402 焊盘。工程默认配合 SCL、SDA 已有合适 3.3 V 上拉的屏幕。屏幕无上拉时按 [完整 BOM](BOM-V1.2.csv) 的“屏无上拉”列各补装 4.7 kΩ。不装屏幕时可再省去 J1。

## 电路分工

| 功能 | 主要器件 | 设计要点 |
|---|---|---|
| 输入与监测 | U1、U5、SW1、R1、R4、C3 | 电池经开关到 VIN。10 kΩ 和 1 kΩ 构成分压，ADC 理想值为 VIN/11，测量前需校准。 |
| 降压与逻辑电源 | U2 RT8289GSP、L1、U3 ME6118A33PG | VIN 降至 +5V，再生成 +3V3。电机和舵机的瞬态负载需要实测。 |
| 控制与下载 | U6 ESP32-S3-WROOM-1-N4、U4 CH340K、Q1、USB1 | USB 转串口接 UART0，BOOT 与 NRST 用于手动操作。 |
| 双轮驱动 | U7、U11 MP6536DU-LF-Z | 两组三相输出，分别配套 IIC2_A 和 IIC2_B 编码器接口。V2 计划中的独立相电流采样未在本版实现。 |
| 舵机 | H1、H3、SERVO、H2 | 4 路信号。H2 决定 H1 和 H3 的舵机电源，SERVO 仅引出信号与地。 |
| OLED | J1、R31、R32、C43、C44 | 背面 1.00 mm 四针，GPIO47/48 软件 I²C。屏幕需自带复位。 |
| IMU 子板 | 02 的 U1 ICM-42688-P、U2 RT9193-33GB | 5 V 输入，本地稳压到 3.3 V。C1 旁路 VDDIO，C2、C7 旁路 VDD，SPI 轮询读取。 |

## 装配图

点击图片可查看原尺寸。图中的红叉表示 EDA 未把该位号列入自动 BOM，包含手工接线孔。选配屏幕的变更以选定的数量列为准。

| 01 正面 | 01 背面 |
|---|---|
| [![主板正面](01-Main-top.png)](01-Main-top.png) | [![主板背面](01-Main-bottom.png)](01-Main-bottom.png) |
| **02 正面** | **02 背面** |
| [![子板正面](02-IMU-top.png)](02-IMU-top.png) | [![子板背面](02-IMU-bottom.png)](02-IMU-bottom.png) |

[OLED 接口原理图](01-OLED-schematic.png) · [IMU 子板原理图](02-IMU-schematic.png) · [独立屏幕示例](../../../../firmware/MMY_OLED_Demo/README.md)

## 验证范围

| 设计检查 | 01 | 02 |
|---|---:|---:|
| 器件位号 | 110 | 18 |
| 比对的引脚编号 | 423 | 57 |
| 原理图与 PCB 网络差异 | 0 | 0 |
| DRC 违规 / 检查失败项 | 0 / 0 | 0 / 0 |
| 飞线 | 0 | 0 |

[检查快照](checks.json)含工程包 SHA-256、Board 映射和关键网络。仅 01、02 完成上述检查。实物未打样，供电余量、驱动温升、IMU 方向与噪声、机构间隙和整机固件均需另行验证。修改电路后要重新检查和导出。

设计依据为国炫学长的[迷你轮足机器人](https://gitee.com/hu-guo-xuan/mini-wheel-foot-robot)公开资料，保留[原始许可](LICENSE-upstream.txt)。
