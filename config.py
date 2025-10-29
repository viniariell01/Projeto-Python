import pygame

pygame.init()
WIDTH, HEIGHT = 1000, 650
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("HackerRodi")

FONT = pygame.font.SysFont("consolas", 32)
SMALL = pygame.font.SysFont("consolas", 24)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
PURPLE = (180, 0, 255)
BLUE = (100, 200, 255)
YELLOW = (255, 255, 100)
CYAN = (0, 255, 255)

COLOR_OPTIONS = [GREEN, PURPLE, BLUE, YELLOW, CYAN]

difficulty_words = {
    "Fácil": ["array", "input", "while", "debug", "bytes", "build", "linux"],
    "Médio": ["backend", "compile", "pointer", "iterate", "decimal", "boolean", "gateway"],
    "Difícil": ["function", "protocol", "terminal", "variable", "operator", "argument", "recursion"],
    "Hackerman": ["asynchronous", "microservices", "encapsulation", "multithreading", "serialization", "refactorization", "virtualization"]
}
