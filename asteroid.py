import pygame
from constants import LINE_WIDTH
from circleshape import CircleShape 
from logger import log_event
import random
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self,x: float, y: float, radius: float) -> None:
        super().__init__(x,y,radius)

    def draw (self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH )

    def update (self, dt):
        self.position+=self.velocity*dt

    def split (self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rangle = random.uniform(20, 50)
        m1 = self.velocity.rotate(rangle)
        m2 = self.velocity.rotate(-rangle)
        nr = self.radius - ASTEROID_MIN_RADIUS

        as1 = Asteroid(self.position.x,self.position.y , nr)
        as2 = Asteroid(self.position.x,self.position.y, nr)

        as1.velocity = m1*1.2
        as2.velocity = m2*1.2

        
        
        
