import pygame
import sys
import math
from settings import *

class Menu:
    def __init__(self, screen, sound_manager=None):
        self.screen = screen
        self.sound_manager = sound_manager
        self.font_large = pygame.font.Font(None, TITLE_FONT_SIZE)
        self.font_medium = pygame.font.Font(None, MENU_FONT_SIZE)
        self.font_small = pygame.font.Font(None, OPTION_FONT_SIZE)
        self.selected_option = 0
        self.current_menu = "main"
        self.sound_enabled = SOUND_ENABLED
        self.animation_time = 0

        self.main_options = ["1 Player", "2 Players", "Options", "Exit"]
        self.options_menu = ["Sound: ON" if self.sound_enabled else "Sound: OFF", "Back"]

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if self.current_menu == "main":
                return self.handle_main_menu_input(event)
            elif self.current_menu == "options":
                return self.handle_options_menu_input(event)
        return None

    def handle_main_menu_input(self, event):
        if event.key == pygame.K_UP:
            self.selected_option = (self.selected_option - 1) % len(self.main_options)
            if self.sound_manager:
                self.sound_manager.play_menu_move()
        elif event.key == pygame.K_DOWN:
            self.selected_option = (self.selected_option + 1) % len(self.main_options)
            if self.sound_manager:
                self.sound_manager.play_menu_move()
        elif event.key == pygame.K_RETURN:
            if self.sound_manager:
                self.sound_manager.play_menu_select()
            if self.selected_option == 0:  # 1 Player
                return "single_player"
            elif self.selected_option == 1:  # 2 Players
                return "two_player"
            elif self.selected_option == 2:  # Options
                self.current_menu = "options"
                self.selected_option = 0
            elif self.selected_option == 3:  # Exit
                pygame.quit()
                sys.exit()
        return None

    def handle_options_menu_input(self, event):
        if event.key == pygame.K_UP:
            self.selected_option = (self.selected_option - 1) % len(self.options_menu)
            if self.sound_manager:
                self.sound_manager.play_menu_move()
        elif event.key == pygame.K_DOWN:
            self.selected_option = (self.selected_option + 1) % len(self.options_menu)
            if self.sound_manager:
                self.sound_manager.play_menu_move()
        elif event.key == pygame.K_RETURN:
            if self.sound_manager:
                self.sound_manager.play_menu_select()
            if self.selected_option == 0:  # Sound toggle
                self.sound_enabled = not self.sound_enabled
                self.options_menu[0] = "Sound: ON" if self.sound_enabled else "Sound: OFF"
                if self.sound_manager:
                    self.sound_manager.set_sound_enabled(self.sound_enabled)
            elif self.selected_option == 1:  # Back
                self.current_menu = "main"
                self.selected_option = 0
        elif event.key == pygame.K_ESCAPE:
            self.current_menu = "main"
            self.selected_option = 0
        return None

    def update(self):
        self.animation_time += 0.1

    def draw(self):
        self.screen.fill(BLACK)
        self.draw_background_pattern()

        if self.current_menu == "main":
            self.draw_main_menu()
        elif self.current_menu == "options":
            self.draw_options_menu()

    def draw_main_menu(self):
        # Draw title
        title = self.font_large.render("PIXEL PADDLE", True, GREEN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)

        # Draw menu options
        y_offset = 250
        for i, option in enumerate(self.main_options):
            color = GREEN if i == self.selected_option else DARK_GREEN
            text = self.font_medium.render(option, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset + i * 60))
            self.screen.blit(text, text_rect)

            # Draw selection cursor
            if i == self.selected_option:
                cursor = self.font_medium.render(">", True, GREEN)
                cursor_rect = cursor.get_rect(center=(text_rect.left - 30, text_rect.centery))
                self.screen.blit(cursor, cursor_rect)

    def draw_options_menu(self):
        # Draw title
        title = self.font_large.render("OPTIONS", True, GREEN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)

        # Draw options
        y_offset = 250
        for i, option in enumerate(self.options_menu):
            color = GREEN if i == self.selected_option else DARK_GREEN
            text = self.font_medium.render(option, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset + i * 60))
            self.screen.blit(text, text_rect)

            # Draw selection cursor
            if i == self.selected_option:
                cursor = self.font_medium.render(">", True, GREEN)
                cursor_rect = cursor.get_rect(center=(text_rect.left - 30, text_rect.centery))
                self.screen.blit(cursor, cursor_rect)

        # Instructions
        instruction = self.font_small.render("Press ESC to go back", True, DARK_GREEN)
        instruction_rect = instruction.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        self.screen.blit(instruction, instruction_rect)

    def draw_background_pattern(self):
        """Draw retro background pattern"""
        # Draw animated grid pattern
        grid_size = 40
        offset = int(self.animation_time * 10) % grid_size

        for x in range(-grid_size, SCREEN_WIDTH + grid_size, grid_size):
            for y in range(-grid_size, SCREEN_HEIGHT + grid_size, grid_size):
                # Animated dots
                dot_x = x + offset
                dot_y = y + offset
                if 0 <= dot_x < SCREEN_WIDTH and 0 <= dot_y < SCREEN_HEIGHT:
                    # Fade effect based on distance from center
                    center_x, center_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
                    dist = math.sqrt((dot_x - center_x)**2 + (dot_y - center_y)**2)
                    alpha = max(0, 30 - int(dist / 10))
                    if alpha > 0:
                        color = (0, alpha, 0)
                        pygame.draw.circle(self.screen, color, (dot_x, dot_y), 2)

        # Draw retro scan lines
        for y in range(0, SCREEN_HEIGHT, 4):
            alpha = int(10 + 5 * math.sin(self.animation_time + y * 0.1))
            if alpha > 0:
                pygame.draw.line(self.screen, (0, alpha, 0), (0, y), (SCREEN_WIDTH, y))

        # Draw border frame
        border_color = (0, 80, 0)
        pygame.draw.rect(self.screen, border_color, (10, 10, SCREEN_WIDTH - 20, SCREEN_HEIGHT - 20), 2)
        pygame.draw.rect(self.screen, border_color, (15, 15, SCREEN_WIDTH - 30, SCREEN_HEIGHT - 30), 1)