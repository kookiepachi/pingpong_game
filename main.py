import pygame
from game.game_engine import GameEngine

# Initialize pygame and mixer
pygame.init()
try:
    pygame.mixer.init()
except pygame.error:
    # Continue without sound if no audio device
    pass

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game engine instance
engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # 🎮 Handle replay choices when Game Over
            if engine.state == "GAME_OVER":
                engine.handle_replay_event(event)

        # Only take input & update when playing
        if engine.state == "PLAYING":
            engine.handle_input()
            engine.update()

        # Render always (both PLAYING & GAME_OVER)
        SCREEN.fill(BLACK)
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
