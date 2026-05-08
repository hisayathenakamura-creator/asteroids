import pygame
from circleshape import CircleShape # type: ignore
from constants import SHOT_RADIUS, LINE_WIDTH # type: ignore


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        # must override
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH) # type: ignore

    def update(self, dt):
        # must override
        self.position += self.velocity * dt