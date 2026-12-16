# OLED 独立调试示例

[源程序](MMY_OLED_Demo.ino) · [J1 针序](../../hardware/pcb/mini-replica/MMY-TwoWheelRobot/PINOUT.md) · [上拉选择](../../hardware/pcb/mini-replica/MMY-TwoWheelRobot/ASSEMBLY.md)

适用于 ESP32-S3 与 SSD1306 128×64 四针 I²C 屏。尚未编译和烧录验证。该草图独立运行，下载会替换板上原程序。先保留原固件，断开电机、舵机和动力电源。

1. 屏幕用 3.3 V 供电。J1 从 1 到 4 脚是 GND、3V3、SCL、SDA。SCL 接 GPIO47，SDA 接 GPIO48。屏幕需带上电复位。主板 R31、R32 默认不焊，若模块无上拉，先在主板各补装 4.7 kΩ。
2. 在 Arduino IDE 安装 ESP32 开发板支持和 [U8g2](https://github.com/olikraus/u8g2/wiki/u8g2setupcpp)。打开同名 `.ino`，选择 ESP32S3 Dev Module，按实际模组配置 Flash。
3. 默认 7 位地址为 `0x3C`。若模块标注 `0x3D`，修改 `kAddress`。程序内部已做左移。SH1106 等控制器还需更换构造函数。
4. 预期前 5 秒显示引脚、运行时间和可用堆内存，后 5 秒显示眨眼表情，循环切换。黑屏时依次排查供电与极性、SCL/SDA、上拉、地址和控制器型号。

程序用软件 I²C，保留两个硬件控制器供 AS5600 使用。整帧发送是同步操作，整合到机器人时应从低优先级任务刷新，避免在电机控制或姿态环里调用 `sendBuffer()`。
