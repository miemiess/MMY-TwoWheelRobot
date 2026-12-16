# MMY-TwoWheelRobot · V2.1 开发交接

更新于 2026-12-17。当前处于 **Phase 0 · 方案与架构设计**。

[项目首页](../README.md) · [方案企划](方案企划.md) · [选型与负载预算](../hardware/bom/选型与负载预算表_待定.md) · [通信协议草案](protocol/README.md)

## 1. 当前共识

- 先验证单体双轮足的自平衡和轻载跟随，再用两台单体拼成四轮足平台，验证校园背包搬运。合体目标载重为 3–5 kg，需结合空重、腿部力臂和电机余量核算。
- 轮毂电机、腿部执行器、功率级、编码器、IMU、电池、上位机和跟随传感器均未定型。V2.1 选型需经项目负责人确认后再进入画板、打样和采购阶段。
- 单体下位机负责 FOC、姿态估计、平衡与遥控接管。上位机先在 PC 上通过 USB/UART 或 Wi-Fi 联调 ROS 2、URDF、RViz2 和轻载跟随，之后再评估机载香橙派。UWB 与视觉是跟随感知候选方案。
- V1.2 已有硬件设计可供参考。V2.1 会重新评估载重和执行器规格，机身尺寸随最终选型调整。

## 2. 现有资产

| 入口 | 内容与状态 |
|---|---|
| [V1.2 硬件](../hardware/pcb/mini-replica/MMY-TwoWheelRobot/README.md) | 嘉立创 EDA 合并工程，01 主板、02 IMU 子板，03 至 05 为历史对照。设计检查已通过，未打样。 |
| [装配说明](../hardware/pcb/mini-replica/MMY-TwoWheelRobot/ASSEMBLY.md) | 01 的 R31、R32 默认不焊，保留背面焊盘。配套使用时 02 的 R7 留空，01 的 R7 必须装。 |
| [屏幕示例](../firmware/MMY_OLED_Demo/README.md) | SSD1306 独立草图，GPIO47、48 软件 I²C，尚未上机。 |
| [通信协议](protocol/README.md) | USB 串口、UART、可选无线调试与双机级联的草案，字段及测试向量待补。 |
| [SUTD 资助与立项思路](SUTD资助与立项思路.md) | 研究经费、原型验证、校园试点和加工资源。 |

`hardware/pcb/v2-midsize/`、`hardware/cad/`、`ros2_ws/src/` 和 `simulation/` 为后续开发预留。公开仓库未收录本机的资料镜像、历史压缩包和早期概念草图。

硬件参考[国炫迷你轮足](https://gitee.com/hu-guo-xuan/mini-wheel-foot-robot)，通信参考[电机版轮足](https://gitee.com/hu-guo-xuan/electric-version-wheel-foot)的串口帧、Modbus CRC-16 和 100 Hz 遥测。V2.1 的实际波特率、控制频率和超时阈值需联调确定。

## 3. V2.1 改板前的设计约束

1. 功率级支持相电流采样，预留测试点和 0 Ω 分段上电跳线。
2. 腿部执行器独立大电流供电，核对峰值负载对主控电源的影响。
3. 预留 3.3 V UART 的 TX、RX、GND，以及机载计算板独立 5 V 供电接口。暂按 4–5 A 评估，待选定计算板后复核。
4. 预留 CAN 或额外 UART，支持双机姿态、腿高和运动指令同步。
5. 保留遥控接管和断连保护，验证上位机异常时下位机的行为。

## 4. 工具与检查

嘉立创 EDA 专业版工程操作使用客户端内置官方 CLI `lceda-pro`。Windows 下先用以下命令确认客户端、目标工程和本机可用接口。

```powershell
Get-Command lceda-pro
lceda-pro doctor
lceda-pro session list
lceda-pro --help
lceda-pro doc api --class-name PCB_ManufactureData
```

旧版 EDA 代理和连接器已停用。修改电路后应在专业版重新检查网络、铺铜、DRC 和飞线，并同步导出工程、装配图、BOM 和检查记录。在仓库根目录运行 `python tools/check_hardware.py` 核对 V1.2 已导出资料。该脚本不执行实时 DRC。

## 5. Phase 0 接下来做什么

1. 填写负载预算表的目标重量、轮径、腿长和单台预算上限，核算单体与合体的电机及关节扭矩。
2. 确认通信帧、单位、校验、序号和超时规则。并行开展 PC 端 ROS 2、SVPWM 和倒立摆仿真。
3. 硬件选型确认后，按电机和执行器外廓启动 V2.1 主板及机械结构设计。
