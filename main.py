import pygame
import sys
from settings import *
from menu import Menu
from game import Game
from sounds import SoundManager

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pixel Paddle - Retro Style")
    clock = pygame.time.Clock()

    sound_manager = SoundManager()
    menu = Menu(screen, sound_manager)
    current_state = "menu"

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if current_state == "menu":
                action = menu.handle_event(event)
                if action == "single_player":
                    game = Game(screen, "single_player", sound_manager)
                    current_state = "game"
                elif action == "two_player":
                    game = Game(screen, "two_player", sound_manager)
                    current_state = "game"

        if current_state == "menu":
            menu.update()
            menu.draw()
        elif current_state == "game":
            result = game.run()
            if result == "quit":
                pygame.quit()
                sys.exit()
            elif result == "menu":
                current_state = "menu"

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()