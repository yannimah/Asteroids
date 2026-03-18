import pygame
import sys
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    asteroidsfield = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    py_clock = pygame.time.Clock()
    dt = 0
    

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        
        screen.fill("black")


        #player.draw(screen)
        updatable.update(dt)
        for astero in asteroids:
            if player.collides_with(astero):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(astero):
                    log_event("asteroid_shot")
                    shot.kill()
                    astero.split()

        for drawab in drawable:
            drawab.draw(screen)

        #player.update(dt)
        pygame.display.flip()
        dt = py_clock.tick(60)       #  pause the game loop until 1/60th of a second has passed.
        dt = dt/1000                 #  amount of time that has passed since the last time it was called (sec)

if __name__ == "__main__":
    main()
