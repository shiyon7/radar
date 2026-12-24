import serial
import numpy as np
from com import *
from graphique import *

PORT = "COM3"
robot = Arduino(PORT)
x = 600
y = 350

def lire_message():
    return [int(x) for x in robot.receive().split(",")]

def position(x, y, angle, dist):
    rad = np.deg2rad(angle)
    x2 = x + np.cos(rad) * dist
    y2 = y - np.sin(rad) * dist
    return (x2, y2)

try:
    while True:
        angle, dist = lire_message()
        mesure = position(x, y, angle, dist)
        go = App(x, y, mesure)
        go.update()
finally:
    robot.close()
