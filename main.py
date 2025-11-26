from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
import pygame

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

running = True
while running:
    log_state()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False # Exit the main loop
    screen.fill("black")
    pygame.display.flip()

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"""Screen width: {SCREEN_WIDTH}
Screen height: {SCREEN_HEIGHT}""")
    

   

if __name__ == "__main__":
    main()
