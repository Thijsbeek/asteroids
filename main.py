import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from  player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

clock = pygame.time.Clock()
dt = 0.0
# player groups
updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()

my_group = pygame.sprite.Group()

# asteroid groups
asteroids = pygame.sprite.Group()

# Shots groups
shots = pygame.sprite.Group()

# containers for the player and asteroid classes
Player.containers = (updatable, drawable)
Asteroid.containers = (asteroids, updatable, drawable)
Shot.containers = (shots, updatable, drawable)
AsteroidField.containers = (updatable)

player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
asteroid_field = AsteroidField()

running = True
while running:
    log_state()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("black")
    dt = clock.tick(60) / 1000
    for sprite in updatable:
        sprite.update(dt)
    for sprite in asteroids:
        if player.collides_with(sprite):
            log_event("player_hit")
            print("Game over!")
            sys.exit()
    for sprite in asteroids:
        for sprite2 in shots:
            if sprite.collides_with(sprite2):
                log_event("asteroid_shot")
                sprite.split()
                sprite2.kill()
    for sprite in drawable:
        sprite.draw(screen)
    pygame.display.flip()
    

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
