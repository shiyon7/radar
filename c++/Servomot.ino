#include <Servo.h>

unsigned long previous;
unsigned long current;
int interval = 5000;

int angle = 0;

Servo Chlo;

Void setup() {
    Chlo.attach(9);
    Serial.begin(9600);
}

Void loop(){
    current = millis();
    if (current - previous >= interval) {
        Chlo.write(angle);
        angle += 5;
        previous = current;
        Serial.println(angle);
    }
    if (angle > 180) {
        angle = 0;
        Chlo.write(angle);
    }
}