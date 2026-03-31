import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
def main():

    pygame.init()

    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")


    #Log starting info
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #clock object
    clock = pygame.time.Clock()

    #delta time
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return




        #Game display
        screen.fill("black")

        #update display
        pygame.display.flip()

        #divide by 1000 to convert milliseconds
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
