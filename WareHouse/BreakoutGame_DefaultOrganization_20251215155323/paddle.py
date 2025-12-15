'''
Paddle class to represent the player's paddle.
'''
import pygame
class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 100, 20)
        self.speed = 10
    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < 800:
            self.rect.x += self.speed
    def draw(self, screen):
        pygame.draw.rect(screen, (255, 255, 255), self.rect)