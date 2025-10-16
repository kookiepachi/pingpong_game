import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        # Initial setup
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height

        # Random initial velocity
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

        # Used for sound triggers
        self.bounced_on_wall = False

    def move(self):
        """Move the ball and handle wall collisions."""
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top wall
        if self.y <= 0:
            self.y = 0
            self.velocity_y *= -1
            self.bounced_on_wall = True

        # Bounce off bottom wall
        elif self.y + self.height >= self.screen_height:
            self.y = self.screen_height - self.height
            self.velocity_y *= -1
            self.bounced_on_wall = True

    def check_collision(self, player, ai):
        """
        Improved collision detection:
        - Only bounce if the ball is moving *toward* the paddle
        - Push ball slightly away to prevent sticking
        - Return True if a collision occurs (used for sound)
        """
        hit = False
        ball_rect = self.rect()
        player_rect = player.rect()
        ai_rect = ai.rect()

        # Collision with player paddle (left side)
        if ball_rect.colliderect(player_rect) and self.velocity_x < 0:
            self.velocity_x *= -1
            self.x = player_rect.x + player_rect.width  # push outside
            hit = True

        # Collision with AI paddle (right side)
        elif ball_rect.colliderect(ai_rect) and self.velocity_x > 0:
            self.velocity_x *= -1
            self.x = ai_rect.x - self.width  # push outside
            hit = True

        return hit

    def reset(self, direction=None):
        """
        Reset ball to the center of the screen.
        Optionally specify a direction to serve the ball.
        """
        self.x = self.screen_width // 2
        self.y = self.screen_height // 2

        # Set velocity direction after reset
        if direction is None:
            self.velocity_x = random.choice([-5, 5])
        else:
            self.velocity_x = 5 * (1 if direction > 0 else -1)

        self.velocity_y = random.choice([-3, 3])
        self.bounced_on_wall = False

    def rect(self):
        """Return the pygame rectangle for collision detection."""
        return pygame.Rect(int(self.x), int(self.y), int(self.width), int(self.height))
