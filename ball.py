import pygame
import random
import math
from settings import *

class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = BALL_SIZE // 2
        self.speed = BALL_SPEED
        self.dx = random.choice([-1, 1]) * self.speed
        self.dy = random.uniform(-0.5, 0.5) * self.speed
        self.rect = pygame.Rect(x - self.radius, y - self.radius, BALL_SIZE, BALL_SIZE)

    def update(self):
        self.x += self.dx
        self.y += self.dy

        # Bounce off top and bottom walls
        if self.y <= self.radius or self.y >= SCREEN_HEIGHT - self.radius:
            self.dy = -self.dy

        self.update_rect()

    def update_rect(self):
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius

    def draw(self, screen):
        pygame.draw.circle(screen, GREEN, (int(self.x), int(self.y)), self.radius)

    def check_collision(self, paddle, sound_manager=None):
        """Check collision with paddle and handle bounce"""
        if self.rect.colliderect(paddle.rect):
            # Play sound effect
            if sound_manager:
                sound_manager.play_paddle_hit()

            # Determine which side of the paddle was hit
            paddle_center_y = paddle.y + paddle.height // 2
            hit_pos = (self.y - paddle_center_y) / (paddle.height // 2)

            # Reverse horizontal direction
            self.dx = -self.dx

            # Adjust vertical direction based on where ball hit paddle
            self.dy = hit_pos * self.speed * 0.8

            # Ensure ball doesn't get stuck in paddle
            if self.dx > 0:  # Moving right
                self.x = paddle.rect.right + self.radius
            else:  # Moving left
                self.x = paddle.rect.left - self.radius

            return True
        return False

    def reset(self):
        """Reset ball to center with random direction"""
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.dx = random.choice([-1, 1]) * self.speed
        self.dy = random.uniform(-0.5, 0.5) * self.speed

    def is_out_of_bounds_left(self):
        return self.x < 0

    def is_out_of_bounds_right(self):
        return self.x > SCREEN_WIDTH