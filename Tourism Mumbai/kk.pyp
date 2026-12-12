/*
  Driver Drowsiness Detection Model
  Arduino UNO + IR Eye-Blink Sensor
  L298N + BO Motor + Buzzer

  Assumption: sensor LOW = eye closed
*/

const byte EYE_SENSOR = 2;
const byte BUZZER = 8;

const byte ENA = 5;
const byte IN1 = 6;
const byte IN2 = 7;

// CHANGE THIS if your sensor outputs HIGH when the eye is closed.
const byte EYE_CLOSED_STATE = LOW;

const unsigned long DROWSY_DELAY = 1200;
const byte MOTOR_SPEED = 180; // 0-255

unsigned long closedSince = 0;
bool alarmActive = false;

void motorForward() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, MOTOR_SPEED);
}

void motorStop() {
  analogWrite(ENA, 0);
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
}

void setup() {
  Serial.begin(9600);

  pinMode(EYE_SENSOR, INPUT);
  pinMode(BUZZER, OUTPUT);

  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);