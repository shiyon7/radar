import serial
import time

class Arduino:
    def __init__(self, port):
        self.ser = serial.Serial(port, 9600, timeout=1)
        time.sleep(2)

    def send(self,mess):
        self.ser.write((mess+"\n").encode())

    def receive(self):
        message = self.ser.readline().decode().strip()
        return message

    def close(self):
        self.ser.close()
