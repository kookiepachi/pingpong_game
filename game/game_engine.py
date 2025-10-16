import pygame
from .paddle import Paddle
from .ball import Ball

# Colors
WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        # Create paddles and ball
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 10, 10, width, height)

        # Scores and target
        self.player_score = 0
        self.ai_score = 0
        self.target_score = 5

        # Fonts
        self.font = pygame.font.SysFont("Arial", 32)
        self.big_font = pygame.font.SysFont("Arial", 56)

        # Game state
        self.state = "PLAYING"  # PLAYING | GAME_OVER
        self.winner_text = ""

        # ---- 🎧 SOUND SETUP ----
        self.snd_paddle = self._load_sound("sounds/paddle.wav")
        self.snd_wall = self._load_sound("sounds/wall.wav")
        self.snd_score = self._load_sound("sounds/score.wav")

    # Load a sound safely (skip if not found)
    def _load_sound(self, path):
        try:
            return pygame.mixer.Sound(path)
        except Exception:
            return None

    # Play a sound safely (skip if unavailable)
    def _play(self, snd):
        try:
            if snd:
                snd.play()
        except Exception:
            pass

    def handle_input(self):
        """Handle player input during gameplay."""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        """Main game update loop."""
        self.ball.move()

        # Wall bounce sound
        if self.ball.bounced_on_wall:
            self._play(self.snd_wall)
            self.ball.bounced_on_wall = False

        # Paddle collision sound
        if self.ball.check_collision(self.player, self.ai):
            self._play(self.snd_paddle)

        # Scoring logic
        if self.ball.x <= 0:
            self.ai_score += 1
            self._play(self.snd_score)
            self.ball.reset(direction=1)
        elif self.ball.x + self.ball.width >= self.width:
            self.player_score += 1
            self._play(self.snd_score)
            self.ball.reset(direction=-1)

        # AI auto track
        self.ai.auto_track(self.ball, self.height)

        # Check for game over
        if self.player_score >= self.target_score:
            self.state = "GAME_OVER"
            self.winner_text = "PLAYER WINS!"
        elif self.ai_score >= self.target_score:
            self.state = "GAME_OVER"
            self.winner_text = "AI WINS!"

    def handle_replay_event(self, event):
        """Handle replay keys after Game Over."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_3:
                self.target_score = 2
                self.reset_match()
            elif event.key == pygame.K_5:
                self.target_score = 3
                self.reset_match()
            elif event.key == pygame.K_7:
                self.target_score = 4
                self.reset_match()
            elif event.key == pygame.K_ESCAPE:
                pygame.event.post(pygame.event.Event(pygame.QUIT))

    def reset_match(self):
        """Reset everything for a new round."""
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset(direction=1)
        self.state = "PLAYING"
        self.winner_text = ""

    def render(self, screen):
        """Draw everything."""
        screen.fill((0, 0, 0))

        # Center line
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())

        # Scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

        # Game Over Screen
        if self.state == "GAME_OVER":
            overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            screen.blit(overlay, (0, 0))

            title = self.big_font.render("GAME OVER", True, WHITE)
            winner = self.font.render(self.winner_text, True, WHITE)
            prompt1 = self.font.render("Press 3, 5, or 7 for Best-of", True, WHITE)
            prompt2 = self.font.render("Press ESC to Exit", True, WHITE)

            screen.blit(title, (self.width // 2 - title.get_width() // 2, self.height // 2 - 120))
            screen.blit(winner, (self.width // 2 - winner.get_width() // 2, self.height // 2 - 60))
            screen.blit(prompt1, (self.width // 2 - prompt1.get_width() // 2, self.height // 2 + 10))
            screen.blit(prompt2, (self.width // 2 - prompt2.get_width() // 2, self.height // 2 + 60))
