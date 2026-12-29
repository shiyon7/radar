#include <Servo.h>
#include <List.hpp>
#define TRIG_pin 2
#define ECHO_pin 3

unsigned long previous;
unsigned long current;

int interval = 5000;
int angle = 0;
int dist = 0;

Servo Clo;

List<int> donnees;
void setup() {
    pinMode(TRIG_pin, OUTPUT);
    pinMode(ECHO_pin, INPUT);
    Clo.attach(9);
    Serial.begin(9600);
    Clo.write(angle);
}


void loop() {
    current = millis();
    if (current - previous >= interval) {
        Clo.write(angle);
        angle += 5;
        previous = current;
        donnees.add(angle);
        donnees.add(dist);
        Serial.println(donnees.get(0));
        Serial.println(donnees.get(1));
        donnees.clear();
    }
    if (angle > 180) {
        angle = 0;
        Clo.write(angle);
    }
    digitalWrite(TRIG_pin, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_pin, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_pin, LOW);

    dist = pulseIn(ECHO_pin, HIGH) * 0.034 / 2;

    delay(200);

} 