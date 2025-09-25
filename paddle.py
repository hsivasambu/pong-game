import pygame
from settings import *

class Paddle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = PADDLE_WIDTH
        self.height = PADDLE_HEIGHT
        self.speed = PADDLE_SPEED
        self.rect = pygame.Rect(x, y, self.width, self.height)

    def move_up(self):
        self.y -= self.speed
        if self.y < 0:
            self.y = 0
        self.update_rect()

    def move_down(self):
        self.y += self.speed
        if self.y > SCREEN_HEIGHT - self.height:
            self.y = SCREEN_HEIGHT - self.height
        self.update_rect()

    def update_rect(self):
        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self, screen):
        pygame.draw.rect(screen, GREEN, self.rect)

    def ai_move(self, ball):
        """Simple AI movement for single player mode"""
        paddle_center = self.y + self.height // 2
        ball_center = ball.y + ball.radius

        if ball_center < paddle_center - 10:
            self.y -= AI_SPEED
        elif ball_center > paddle_center + 10:
            self.y += AI_SPEED

        # Keep paddle within bounds
        if self.y < 0:
            self.y = 0
        elif self.y > SCREEN_HEIGHT - self.height:
            self.y = SCREEN_HEIGHT - self.height

        self.update_rect()