const int POT = A0;
const int RED = 9;
const int GREEN = 10;
const int BLUE = 11;
const int BUZZER = 8;
const bool INVERT = false;

float minV = 198;
float maxV = 242;

void setColor(int r, int g, int b) {
  analogWrite(RED, INVERT ? 255 - r : r);
  analogWrite(GREEN, INVERT ? 255 - g : g);
  analogWrite(BLUE, INVERT ? 255 - b : b);
}

void readCommand() {
  String cmd = Serial.readStringUntil('\n');
  if (cmd.startsWith("LIM:")) {
    int comma = cmd.indexOf(',');
    if (comma > 4) {
      minV = cmd.substring(4, comma).toFloat();
      maxV = cmd.substring(comma + 1).toFloat();
    }
  }
}

void setup() {
  Serial.begin(9600);
  pinMode(RED, OUTPUT);
  pinMode(GREEN, OUTPUT);
  pinMode(BLUE, OUTPUT);
  pinMode(BUZZER, OUTPUT);
}

void loop() {
  if (Serial.available()) readCommand();
  float voltage = 180 + analogRead(POT) * 80.0 / 1023.0;
  bool alarm = voltage < minV || voltage > maxV;
  if (voltage < minV) setColor(0, 0, 255);
  else if (voltage > maxV) setColor(255, 0, 0);
  else setColor(0, 255, 0);
  digitalWrite(BUZZER, alarm ? HIGH : LOW);
  Serial.print("V:");
  Serial.print(voltage, 1);
  Serial.println(alarm ? ",A" : ",N");
  delay(500);
}

