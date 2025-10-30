import pygame
import random
import os

pygame.mixer.init()

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        # Load sounds from parent directory (where main.py and .wav files are)
        try:
            base_path = os.path.dirname(os.path.abspath(__file__))
            parent_path = os.path.dirname(base_path)
            self.paddle_sound = pygame.mixer.Sound(os.path.join(parent_path, "paddle.wav"))
            self.wall_sound = pygame.mixer.Sound(os.path.join(parent_path, "wall.wav"))
            self.score_sound = pygame.mixer.Sound(os.path.join(parent_path, "score.wav"))
        except Exception as e:
            self.paddle_sound = None
            self.wall_sound = None
            self.score_sound = None

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            if self.wall_sound:
                self.wall_sound.play()

    def check_collision(self, player, ai):
        ball_rect = self.rect()
        player_rect = player.rect()
        ai_rect = ai.rect()
        collided = False

        # Player paddle collision
        if self.velocity_x < 0 and ball_rect.colliderect(player_rect):
            self.x = player_rect.right
            self.velocity_x *= -1
            collided = True

        # AI paddle collision
        elif self.velocity_x > 0 and ball_rect.colliderect(ai_rect):
            self.x = ai_rect.left - self.width
            self.velocity_x *= -1
            collided = True

        if collided and self.paddle_sound:
            self.paddle_sound.play()

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])
        if self.score_sound:
            self.score_sound.play()

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
