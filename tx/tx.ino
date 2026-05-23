#include <SPI.h>
#include <LoRa.h>
#include <Wire.h>
#include <Adafruit_BMP280.h>
#include <mbedtls/md.h>

Adafruit_BMP280 bmp;

// --------------------
// LORA PINS TBEAM
// --------------------
#define SCK     5
#define MISO    19
#define MOSI    27
#define SS      18
#define RST     23
#define DIO0    26

// --------------------
const char* SECRET =
  "YOUR_SECRET";

int counter = 0;

float altBase = 0;

// --------------------
String signPayload(String msg) {

  byte hmacResult[32];

  mbedtls_md_context_t ctx;

  const mbedtls_md_info_t* info =
    mbedtls_md_info_from_type(
      MBEDTLS_MD_SHA256
    );

  mbedtls_md_init(&ctx);

  mbedtls_md_setup(
    &ctx,
    info,
    1
  );

  mbedtls_md_hmac_starts(
    &ctx,
    (const unsigned char*)SECRET,
    strlen(SECRET)
  );

  mbedtls_md_hmac_update(
    &ctx,
    (const unsigned char*)msg.c_str(),
    msg.length()
  );

  mbedtls_md_hmac_finish(
    &ctx,
    hmacResult
  );

  mbedtls_md_free(&ctx);

  String out = "";

  for (int i = 0; i < 32; i++) {

    if (hmacResult[i] < 16)
      out += "0";

    out += String(
      hmacResult[i],
      HEX
    );
  }

  return out;
}

// --------------------
void setup() {

  Serial.begin(115200);

  Wire.begin(21, 22);

  // BMP280
  if (!bmp.begin(0x76)) {

    Serial.println("[!] BMP280 FAIL");

    while (1);
  }

  // CALIB ALT BASE
  float sum = 0;

  for (int i = 0; i < 20; i++) {

    sum += bmp.readAltitude(1013.25);

    delay(50);
  }

  altBase = sum / 20.0;

  // LORA
  SPI.begin(
    SCK,
    MISO,
    MOSI,
    SS
  );

  LoRa.setPins(
    SS,
    RST,
    DIO0
  );

  if (!LoRa.begin(868E6)) {

    Serial.println("[!] LORA FAIL");

    while (1);
  }

  Serial.println("[+] TX READY");
}

// --------------------
void loop() {

  float temp =
    bmp.readTemperature();

  float press =
    bmp.readPressure() / 100.0F;

  float altRaw =
    bmp.readAltitude(1013.25);

  float alt =
    altRaw - altBase;

  counter++;

  String base =
    String(counter) + "," +
    String(alt, 2) + "," +
    String(temp, 2) + "," +
    String(press, 2);

  String mac =
    signPayload(base);

  String packet =
    base + "," + mac;

  // ----------------
  // SEND LORA
  // ----------------
  LoRa.beginPacket();

  LoRa.print(packet);

  LoRa.endPacket();

  // DEBUG USB
  Serial.println(packet);

  delay(1000);
}
