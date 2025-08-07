import pygame, random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            pass
        else:
            random_angle = random.uniform(20, 50)
            first = self.velocity.rotate(random_angle) 
            second = self.velocity.rotate(-random_angle) 
            newRadius = self.radius-ASTEROID_MIN_RADIUS
            firstAsteroid = Asteroid(self.position.x, self.position.y, newRadius)
            secondAsteroid = Asteroid(self.position.x, self.position.y, newRadius)
            firstAsteroid.velocity = first*1.2
            secondAsteroid.velocity = second*1.2