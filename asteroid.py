import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        # initialize the sprite and common attributes
        super().__init__(x, y, radius)

    def draw(self, screen):
        # draw at current position vector
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        # move based on current velocity (spawn sets this)
        self.position += self.velocity * dt