import pygame
from queue import Empty

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class App:
    def __init__(self, x, y, mesures, stop_event):
        pygame.init()
        self.x = x
        self.y = y
        self.mesures = mesures
        self.stop_event = stop_event
        self.screen = pygame.display.set_mode((1200, 700))
        self.clock = pygame.time.Clock()
        self.run = True
        self.points = []

    def point(self, mesure):
        self.points.append(Point(round(mesure[0]), round(mesure[1])))

    def update(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
                    self.stop_event.set()
            while True:
                try:
                    mesure = self.mesures.get_nowait()
                    self.point(mesure)
                except Empty:
                    break
            self.screen.fill("black")
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()

    def draw(self):
        pygame.draw.circle(self.screen, "green", (self.x,self.y), 500)
        for p in self.points:
            pygame.draw.circle(self.screen, "white", (p.x, p.y), 10)
