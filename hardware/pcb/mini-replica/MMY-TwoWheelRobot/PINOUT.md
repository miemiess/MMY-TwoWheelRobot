# V1.2 接口与接线

[硬件总览](README.md) · [装配说明](ASSEMBLY.md) · [实物选配清单](BOM-IMU-and-OLED.csv)

按端子编号和网络名制作线束。底面装配图可能呈镜像，线色和插头朝向不能代替针号。下表中 1、2、3 等指连接器焊盘号，U6 的物理脚号与 GPIO 编号分开标注。

## 01 主板 J1 · 四线 OLED

JST SH 1.00 mm 立贴座 BM04B-SRSS-TB(LF)(SN)，立创 C160390，位于主板背面。选择 3.3 V 供电、3.3 V 逻辑、带上电复位的 I²C 屏。无单独 RST。固定焊盘 0 接 GND。

| J1 | 丝印 | 屏幕端 | 主板网络 | ESP32-S3 |
|---|---|---|---|---|
| 1 | G | GND | GND | 地 |
| 2 | + | VCC | +3V3 | 3.3 V 供电 |
| 3 | C | SCL / SCK | OLED_SCL | U6.24 · GPIO47 |
| 4 | D | SDA | OLED_SDA | U6.25 · GPIO48 |

R31（SCL）和 R32（SDA）默认留空。若屏幕未提供上拉，按[装配说明](ASSEMBLY.md)在背面两个 0402 位置各补装 4.7 kΩ 到 +3V3。

U6.26 为 GPIO45，保持空闲。更换模组前核对 [乐鑫引脚表](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) 的电压域，N16R16V 版本的 GPIO47、48 工作在 1.8 V。线束另一端先核对 VCC 与 GND 的顺序，不能仅凭“四针”判定直通。

[OLED 原理图](01-OLED-schematic.png) · [主板背面](01-Main-bottom.png) · [调试示例](../../../../firmware/MMY_OLED_Demo/README.md)

## 主板 IMU ↔ 子板 H1

2.54 mm 单排 8 针。主板 IMU 为母座 C2897371，子板 H1 为公排针 C492407。接口给子板送 5 V，子板 U2 转换为 3.3 V。SPI 信号为主控逻辑电平。

| 针号 | 01 主板 IMU | 02 子板 H1 | 说明 |
|---|---|---|---|
| 1 | +5V | +5V | 两端方形焊盘对齐 |
| 2 | GND | GND | 共地 |
| 3 | SCLK | SCLK | 时钟，U6.15 |
| 4 | MOSI | MOSI | 主控发往传感器，U6.17 |
| 5 | MISO | MISO | 传感器返回主控，U6.18 |
| 6 | CS1 | CS1 | 片选，U6.21 |
| 7 | 空闲 | INT1 | 此版主板没有接收中断信号 |
| 8 | GND | H_INT2 | **子板 R7 留空**，隔开传感器 INT2 |

使用 SPI 轮询。子板顶视图左下角为原点，1 脚中心 (1.270, 19.050) mm。两个 Ø3.0 mm 非金属化孔中心 (13.621, 2.000) 和 (13.621, 18.320) mm，中心距 16.32 mm。尺寸从公开图还原，开模或打印支架前要用样件核对。

[子板原理图](02-IMU-schematic.png) · [子板正面](02-IMU-top.png) · [子板背面](02-IMU-bottom.png)

## 01 主板其余接口

| 端子 | 按 1 脚起的顺序 | 接线提醒 |
|---|---|---|
| U1、U5 | GND · BAT_IN | 两处并在同一电池输入 |
| SW1 | 空闲 · BAT_IN · VIN | 外接开关跨 2、3 |
| H2 | +5V · SERVO_V · VIN | [舵机供电选择](ASSEMBLY.md)，不可同时接通两路 |
| H1 | SERVO1 · SERVO2 · SERVO_V · SERVO_V · GND · GND | 两路舵机，电源取自 H2 |
| H3 | SERVO3 · SERVO4 · SERVO_V · SERVO_V · GND · GND | 两路舵机，电源取自 H2 |
| SERVO | SERVO1 · SERVO2 · SERVO3 · SERVO4 · GND | 只有信号和地，没有舵机电源 |
| Motor_A | PH_3_A · PH_2_A · PH_1_A | A、B 两座相序相反，分别确认转向 |
| Motor_B | PH_1_B · PH_2_B · PH_3_B | 相序以实物与控制程序校准结果为准 |
| IIC2_A、IIC2_B | SDA · SCL · GND · +3V3 | 各接一个编码器，针序与 J1 不同，不能混插 |
| UART0 | +5V · GND · USART0_RX · USART0_TX | 与板载 CH340K 共线 |
| UART1 | +5V · GND · RX1 · TX1 | 与 Touch 共线 |
| UART2 | +5V · GND · RX2 · TX2 | RX2 还连到 SBUS 接收电路 |
| Touch | GND · +5V · GND · RX1 · TX1 | 串口屏，不能当作 OLED 接口 |
| SBUS | GND · +5V · SBUS_IN | 经 Q2 和电阻网络到 RX2 |

表中 RX、TX 从主板视角命名。串口电源脚为 +5V，信号按 3.3 V 逻辑对接。独立供电时先共地，TX 与 RX 交叉，不要把两个输出同时驱动到同一 RX。四针与五针贴片插座的额外固定焊盘接地，不占线束芯数。
