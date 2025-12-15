'''
Brick class to represent a single brick.
'''
import pygame
class Brick:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 70, 20)
    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)