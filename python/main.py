import serial
import numpy
from com import *

PORT = "COM3"
robot = Arduino(PORT)

def lire_message():
    return [int(x) for x in robot.receive().split(",")]

try:
    while True:
        pass
finally:
    robot.close()
