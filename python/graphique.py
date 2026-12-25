import pygame

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class App:
    def __init__(self, x, y, mesure):
        pygame.init()
        self.x = x
        self.y = y
        self.mesure = mesure
        self.screen = pygame.display.set_mode((1200, 700))
        self.clock = pygame.time.Clock()
        self.run = True
        self.points = []

    def point(self):
        self.points.append(Point(self.mesure[0], self.mesure[1]))

    def update(self):
        while self.run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.run = False
            self.screen.fill("black")
            self.point()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()

    def draw(self):
        pygame.draw.circle(self.screen, "green", (self.x,self.y), 300)
        for p in self.points:
            pygame.draw.circle(self.screen, "white", (p.x, p.y), 10)
