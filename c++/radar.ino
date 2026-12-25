#include <Servo.h>
#define TRIG_pin 2
#define ECHO_pin 3

unsigned long previous;
unsigned long current;

int interval = 5000;
int angle = 0;
int dist = 0;

Servo Chlo;

void setup() {
    pinMode(TRIG_pin, OUTPUT);
    pinMode(ECHO_pin, INPUT);
    Chlo.attach(9);
    Serial.begin(9600);
    Chlo.write(angle);
}


void loop() {
    current = millis();
    if (current - previous >= interval) {
        Chlo.write(angle);
        angle += 5;
        previous = current;
        Serial.println(angle);
        Serial.println(dist);
    }
    if (angle > 180) {
        angle = 0;
        Chlo.write(angle);
    }
    digitalWrite(TRIG_pin, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_pin, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_pin, LOW);

    dist = pulseIn(ECHO_pin, HIGH) * 0.034 / 2;

    delay(200);

}

