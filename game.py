import pygame
import sys
from settings import *
from paddle import Paddle
from ball import Ball

class Game:
    def __init__(self, screen, game_mode, sound_manager=None):
        self.screen = screen
        self.game_mode = game_mode  # "single_player" or "two_player"
        self.sound_manager = sound_manager
        self.clock = pygame.time.Clock()
        self.running = True

        # Create paddles
        self.player1 = Paddle(30, SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.player2 = Paddle(SCREEN_WIDTH - 50, SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2)

        # Create ball
        self.ball = Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        # Scores
        self.player1_score = 0
        self.player2_score = 0

        # Font for score display
        self.font = pygame.font.Font(None, 64)
        self.small_font = pygame.font.Font(None, 32)

        # Game state
        self.game_over = False
        self.winner = None

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                elif self.game_over and event.key == pygame.K_r:
                    self.reset_game()

        # Handle continuous key presses
        keys = pygame.key.get_pressed()

        # Player 1 controls (WASD)
        if keys[pygame.K_w]:
            self.player1.move_up()
        if keys[pygame.K_s]:
            self.player1.move_down()

        # Player 2 controls
        if self.game_mode == "two_player":
            # Arrow keys for player 2
            if keys[pygame.K_UP]:
                self.player2.move_up()
            if keys[pygame.K_DOWN]:
                self.player2.move_down()
        else:
            # AI controls player 2
            self.player2.ai_move(self.ball)

        return None

    def update(self):
        if not self.game_over:
            self.ball.update()

            # Check paddle collisions
            self.ball.check_collision(self.player1, self.sound_manager)
            self.ball.check_collision(self.player2, self.sound_manager)

            # Check scoring
            if self.ball.is_out_of_bounds_left():
                self.player2_score += 1
                self.ball.reset()
                self.check_game_over()
            elif self.ball.is_out_of_bounds_right():
                self.player1_score += 1
                self.ball.reset()
                self.check_game_over()

    def check_game_over(self):
        if self.player1_score >= WINNING_SCORE:
            self.game_over = True
            self.winner = "Player 1"
        elif self.player2_score >= WINNING_SCORE:
            self.game_over = True
            if self.game_mode == "single_player":
                self.winner = "Computer"
            else:
                self.winner = "Player 2"

    def reset_game(self):
        self.player1_score = 0
        self.player2_score = 0
        self.game_over = False
        self.winner = None
        self.ball.reset()

    def draw(self):
        self.screen.fill(BLACK)

        # Draw center line
        for y in range(0, SCREEN_HEIGHT, 20):
            pygame.draw.rect(self.screen, DARK_GREEN, (SCREEN_WIDTH // 2 - 2, y, 4, 10))

        # Draw paddles
        self.player1.draw(self.screen)
        self.player2.draw(self.screen)

        # Draw ball
        self.ball.draw(self.screen)

        # Draw scores
        player1_text = self.font.render(str(self.player1_score), True, GREEN)
        player2_text = self.font.render(str(self.player2_score), True, GREEN)

        self.screen.blit(player1_text, (SCREEN_WIDTH // 4, 50))
        self.screen.blit(player2_text, (3 * SCREEN_WIDTH // 4 - player2_text.get_width(), 50))

        # Draw controls info
        if self.game_mode == "single_player":
            control_text = self.small_font.render("WASD to move | ESC for menu", True, DARK_GREEN)
        else:
            control_text = self.small_font.render("P1: WASD | P2: Arrow Keys | ESC for menu", True, DARK_GREEN)

        control_rect = control_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
        self.screen.blit(control_text, control_rect)

        # Draw game over screen
        if self.game_over:
            self.draw_game_over()

    def draw_game_over(self):
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))

        # Winner text
        winner_text = self.font.render(f"{self.winner} Wins!", True, GREEN)
        winner_rect = winner_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(winner_text, winner_rect)

        # Restart instruction
        restart_text = self.small_font.render("Press R to play again | ESC for menu", True, GREEN)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(restart_text, restart_rect)

    def run(self):
        while self.running:
            action = self.handle_events()
            if action == "quit":
                return "quit"
            elif action == "menu":
                return "menu"

            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(FPS)

        return "menu"