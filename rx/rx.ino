#include <SPI.h>
#include <LoRa.h>

#define SS   18
#define RST  23
#define DIO0 26

#define SCK  5
#define MISO 19
#define MOSI 27

void setup() {
  Serial.begin(115200);
  delay(2000);

  SPI.begin(SCK, MISO, MOSI, SS);
  LoRa.setPins(SS, RST, DIO0);

  if (!LoRa.begin(868E6)) {
    Serial.println("LoRa FAIL");
    while (1);
  }

  Serial.println("RX READY");
}

void loop() {
  int packetSize = LoRa.parsePacket();

  if (packetSize) {
    String msg = "";

    while (LoRa.available()) {
      msg += (char)LoRa.read();
    }

    int rssi = LoRa.packetRssi();

    Serial.print(msg);
    Serial.print(",RSSI:");
    Serial.println(rssi);
  }
}
