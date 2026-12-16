// MMY-TwoWheelRobot V1.2 | J1: 1 GND, 2 3V3, 3 SCL, 4 SDA.
// Standalone ESP32-S3 display test. Disconnect motors and servos first.
// Arduino IDE library: U8g2 by oliver. No hardware I2C port is used.
#include <Arduino.h>
#include <U8g2lib.h>

constexpr uint8_t kScl = 47;
constexpr uint8_t kSda = 48;
constexpr uint8_t kAddress = 0x3C;  // Change to 0x3D if specified on the module.
U8G2_SSD1306_128X64_NONAME_F_SW_I2C oled(U8G2_R0, kScl, kSda, U8X8_PIN_NONE);

void drawStatus(uint32_t now) {
  oled.setFont(u8g2_font_6x12_tf);
  oled.drawStr(0, 11, "MMY-TwoWheelRobot");
  oled.drawHLine(0, 15, 128);
  oled.setCursor(0, 29);
  oled.print("SCL47 SDA48 0x");
  oled.print(kAddress, HEX);
  oled.setCursor(0, 45);
  oled.print("Uptime ");
  oled.print(now / 1000U);
  oled.print(" s");
  oled.setCursor(0, 60);
  oled.print("Free heap ");
  oled.print(ESP.getFreeHeap() / 1024U);
  oled.print(" KiB");
}

void drawFace(uint32_t phase) {
  const bool blink = (phase >= 1550 && phase < 1880) ||
                     (phase >= 3930 && phase < 4250);
  const int shift = phase < 1550 ? 0 : (phase < 3000 ? -6 : 6);
  for (int x = 35; x <= 93; x += 58) {
    if (blink) {
      oled.drawRBox(x - 13, 29, 26, 5, 2);
    } else {
      oled.drawRBox(x - 12 + shift, 13, 24, 33, 10);
      oled.setDrawColor(0);
      oled.drawDisc(x - 4 + shift, 21, 3);
      oled.setDrawColor(1);
    }
  }
  oled.drawLine(55, 49, 60, 53);
  oled.drawHLine(60, 53, 9);
  oled.drawLine(68, 53, 73, 49);
}

void setup() {
  // U8g2 takes the 7-bit address shifted left by one bit.
  oled.setI2CAddress(kAddress << 1);
  oled.begin();
}

void loop() {
  static uint32_t lastFrame = 0;
  const uint32_t now = millis();
  const uint32_t phase = now % 10000U;
  if (now - lastFrame < (phase < 5000 ? 500U : 150U)) {
    delay(1);
    return;
  }
  lastFrame = now;
  oled.clearBuffer();
  if (phase < 5000) {
    drawStatus(now);
  } else {
    drawFace(phase - 5000);
  }
  // Software I2C sends the entire frame synchronously. Keep it out of FOC.
  oled.sendBuffer();
}
