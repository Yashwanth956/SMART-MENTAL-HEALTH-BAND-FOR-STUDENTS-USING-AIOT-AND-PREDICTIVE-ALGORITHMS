#include <DHT.h>
#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>
#include <PulseSensorPlayground.h>

#define DHTPIN D4
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

Adafruit_MPU6050 mpu;

#define PULSE_PIN A0
PulseSensorPlayground pulseSensor;

int BPM = 0;
int SpO2 = 0;

void setup() {
  Serial.begin(115200);
  delay(2000);   // 🔥 removes boot garbage
  Serial.println("START");

  dht.begin();
  Wire.begin(D2, D1);

  if (!mpu.begin()) {
    Serial.println("MPU not found");
    while (1);
  }

  pulseSensor.analogInput(PULSE_PIN);
  pulseSensor.setThreshold(550);
  pulseSensor.begin();
}

void loop() {
  delay(2000);

  float t = dht.readTemperature();
  float h = dht.readHumidity();

  if (isnan(t) || isnan(h)) return;

  sensors_event_t a, g, temp;
  mpu.getEvent(&a, &g, &temp);

  BPM = pulseSensor.getBeatsPerMinute();
  if (BPM <= 0) BPM = 0;

  // ---------------- SpO2 estimation ----------------
  if (BPM > 0 && BPM <= 60) SpO2 = 99;
  else if (BPM <= 100) SpO2 = 98;
  else if (BPM <= 120) SpO2 = 95;
  else if (BPM <= 140) SpO2 = 93;
  else SpO2 = 90;

  // ---------------- CLEAN CSV OUTPUT ----------------
  Serial.print(millis()); Serial.print(",");
  Serial.print(t); Serial.print(",");
  Serial.print(h); Serial.print(",");
  Serial.print(BPM); Serial.print(",");
  Serial.print(SpO2); Serial.print(",");
  Serial.print(a.acceleration.x); Serial.print(",");
  Serial.print(a.acceleration.y); Serial.print(",");
  Serial.println(a.acceleration.z);
}
