import serial
import numpy as np
import threading
from queue import Queue
from com import *
from graphique import *

PORT = "COM3"
robot = Arduino(PORT)
x = 600
y = 350
mesures = Queue()
stop_event = threading.Event()

def lire_message():
    message = robot.receive()
    if not message:
        return None
    return [int(x) for x in robot.receive().split(",")]

def position(x, y, angle, dist):
    rad = np.deg2rad(angle)
    x2 = x + np.cos(rad) * dist
    y2 = y - np.sin(rad) * dist
    return (x2, y2)

def calcul():
    try:
        while not stop_event.is_set():
            result = lire_message()
            if result is None:
                continue
            angle, dist = lire_message()
            mesure = position(x, y, angle, dist)
            mesures.put(mesure)
    finally:
        robot.close()

t1 = threading.Thread(target=calcul)

t1.start()
go = App(x, y, mesures, stop_event)
go.update()
t1.join()
