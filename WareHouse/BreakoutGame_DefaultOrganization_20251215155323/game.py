'''
Game class to manage the game loop and state.
'''
import pygame
from paddle import Paddle
from ball import Ball
from brick import Brick
from score import Score
class Game:
    def __init__(self):
        self.width = 800
        self.height = 600
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Breakout Game")
        self.clock = pygame.time.Clock()
        self.running = True
        self.paddle = Paddle(self.width // 2 - 50, self.height - 30)
        self.ball = Ball(self.width // 2, self.height - 50)
        self.bricks = self.create_bricks()
        self.score = Score()
    def create_bricks(self):
        bricks = []
        for i in range(5):
            for j in range(10):
                brick = Brick(j * 75 + 10, i * 30 + 10)
                bricks.append(brick)
        return bricks
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    def update(self):
        self.paddle.move()
        self.ball.move(self.paddle, self.bricks, self.score)
        if self.ball.rect.bottom >= self.height:
            self.display_game_over()
            self.running = False  # End the game if the ball hits the bottom
    def draw(self):
        self.screen.fill((0, 0, 0))
        self.paddle.draw(self.screen)
        self.ball.draw(self.screen)
        for brick in self.bricks:
            brick.draw(self.screen)
        self.score.draw(self.screen)
        pygame.display.flip()
    def display_game_over(self):
        font = pygame.font.Font(None, 74)
        text = font.render("Game Over", True, (255, 0, 0))
        text_rect = text.get_rect(center=(self.width // 2, self.height // 2))
        self.screen.blit(text, text_rect)
        pygame.display.flip()
        pygame.time.delay(2000)  # Delay to show the message before closing
    def reset(self):
        self.bricks = self.create_bricks()
        self.score.reset()
        self.ball.reset()