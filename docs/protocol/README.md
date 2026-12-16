# MMY-TwoWheelRobot · V2.1 通信协议草案

[项目首页](../../README.md) · [方案企划](../方案企划.md)

> **当前状态**　下位机固件和 ROS 2 桥接节点将共用这里的帧定义。以下是设计目标，帧格式尚未定稿，`mmy_bridge` 和协议头文件尚未实现。

## 1. 设计原则
- **链路无关**：同一套二进制帧格式需同时适配 **USB-TTL 串口（Phase 2 连 PC）**、**硬件 UART（Phase 3 连香橙派）** 与 **WiFi UDP（可选无线调试）**。
- **高可靠与安全兜底**：
  - 紧凑 1 字节对齐（`#pragma pack(push, 1)`，小端序）；
  - 固定双字节帧头 + 长度 + **Modbus CRC-16** 校验（参考[电机版轮足](https://gitee.com/hu-guo-xuan/electric-version-wheel-foot)）；
  - 上行遥测目标 **100 Hz**，下行指令目标 **20–100 Hz**，带序号与心跳超时保护（超时自动减速/卸力）。
- **面向 4 足合体的多机扩展**：
  - 预留节点/单元 ID（`unit_id`）及双机级联同步帧定义，支持单体运行（`/unit_a`）与双机合体协同（`/unit_a` + `/unit_b`）。

## 2. 待冻结内容（Phase 0 末期完成）
- [ ] `protocol_v1.h`：C/C++ 共享结构体头文件（供 ESP32 固件与 ROS 2 C++ 节点直接 `#include`）
- [ ] `protocol_v1.md`：字段单位、量程限幅、状态位定义、错误码与波特率实测记录
- [ ] 双机合体级联帧（CAN / UART）同步字段定义
