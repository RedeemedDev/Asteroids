import pygame, random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from logger import log_event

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

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            aster_1_vector = self.velocity.rotate(angle)
            aster_2_vector = self.velocity.rotate(-angle)
            aster_radius = self.radius - ASTEROID_MIN_RADIUS
            aster_1 = Asteroid(self.position, self.position, aster_radius)
            aster_2 = Asteroid(self.position, self.position, aster_radius)
            aster_1.velocity = aster_1_vector * 1.2
            aster_2.velocity = aster_2_vector * 1.2