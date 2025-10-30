import pygame
from game.game_engine import GameEngine

pygame.init()

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()
FPS = 60

def show_replay_screen():
    font = pygame.font.SysFont("Arial", 30)
    SCREEN.fill(BLACK)
    texts = [
        "Press 3 for Best of 3",
        "Press 5 for Best of 5",
        "Press 7 for Best of 7",
        "Press ESC to Exit"
    ]
    for i, text in enumerate(texts):
        label = font.render(text, True, WHITE)
        SCREEN.blit(label, (WIDTH//2 - 150, 200 + i*50))
    pygame.display.flip()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return None
                elif event.key == pygame.K_3:
                    return 2
                elif event.key == pygame.K_5:
                    return 3
                elif event.key == pygame.K_7:
                    return 4

def show_game_over_screen(winner):
    font = pygame.font.SysFont("Arial", 48)
    SCREEN.fill(BLACK)
    winner_text = font.render(f"{winner} Wins!", True, WHITE)
    SCREEN.blit(winner_text, (WIDTH//2 - 150, HEIGHT//2 - 24))
    pygame.display.flip()
    pygame.time.delay(2000)  # Keep the message visible for 2 seconds

def main():
    max_score = 5
    running = True
    
    while running:
        engine = GameEngine(WIDTH, HEIGHT)
        engine.max_score = max_score
        
        game_running = True
        while game_running:
            SCREEN.fill(BLACK)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    game_running = False

            engine.handle_input()
            game_over = engine.update()
            engine.render(SCREEN)

            pygame.display.flip()
            clock.tick(FPS)
            
            if game_over:
                show_game_over_screen(engine.winner)
                max_score = show_replay_screen()
                if max_score is None:
                    running = False
                game_running = False

    pygame.quit()

if __name__ == "__main__":
    main()
