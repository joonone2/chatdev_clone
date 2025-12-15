'''
Ball class to represent the ball in the game.
'''
import pygame
class Ball:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 15, 15)
        self.speed_x = 5
        self.speed_y = -5
    def move(self, paddle, bricks, score):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.left <= 0 or self.rect.right >= 800:
            self.speed_x = -self.speed_x
        if self.rect.top <= 0:
            self.speed_y = -self.speed_y
        if self.rect.colliderect(paddle.rect):
            self.speed_y = -self.speed_y
        for brick in bricks[:]:
            if self.rect.colliderect(brick.rect):
                bricks.remove(brick)
                score.increment()
                self.speed_y = -self.speed_y
    def draw(self, screen):
        pygame.draw.ellipse(screen, (255, 255, 255), self.rect)
    def reset(self):
        self.rect.x = 400
        self.rect.y = 300
        self.speed_x = 5
        self.speed_y = -5