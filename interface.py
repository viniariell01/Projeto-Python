import pygame
import sys
from config import *

def desenhar_menu():
    WIN.fill(BLACK)
    titulo = FONT.render("HackerRodi", True, GREEN)
    WIN.blit(titulo, (WIDTH//2 - titulo.get_width()//2, 100))
    botoes = []
    for i, modo in enumerate(difficulty_words):
        rect = pygame.Rect(WIDTH//2 - 150, 180 + i*60, 300, 50)
        pygame.draw.rect(WIN, GREEN, rect, border_radius=10)
        WIN.blit(FONT.render(modo, True, BLACK), (rect.x+90, rect.y+5))
        botoes.append((rect, modo))
    sair_btn = pygame.Rect(WIDTH//2 - 150, 180 + 4*60, 300, 50)
    pygame.draw.rect(WIN, (150, 0, 0), sair_btn, border_radius=10)
    WIN.blit(FONT.render("Sair", True, WHITE), (sair_btn.x+110, sair_btn.y+5))
    pygame.display.update()
    return botoes, sair_btn

def menu_jogadores(JOGADORES):
    nomes = ["", ""]
    cores = [0, 1]
    caixas = [pygame.Rect(WIDTH//2 - 150, 200 + i*120, 300, 40) for i in range(2)]
    ativo = [False, False]
    while True:
        WIN.fill(BLACK)
        WIN.blit(FONT.render("Configurar Jogadores", True, GREEN), (WIDTH//2 - 200, 50))
        for i in range(2):
            pygame.draw.rect(WIN, JOGADORES[i]["cor"], caixas[i], 3)
            nome_txt = SMALL.render(nomes[i] or f"Jogador {i+1}", True, WHITE)
            WIN.blit(nome_txt, (caixas[i].x + 10, caixas[i].y + 5))
            cor_btn = pygame.Rect(caixas[i].x + 320, caixas[i].y, 40, 40)
            pygame.draw.rect(WIN, COLOR_OPTIONS[cores[i]], cor_btn)
        pygame.display.update()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN:
                for i in range(2):
                    ativo[i] = caixas[i].collidepoint(e.pos)
                    if pygame.Rect(caixas[i].x + 320, caixas[i].y, 40, 40).collidepoint(e.pos):
                        cores[i] = (cores[i]+1) % len(COLOR_OPTIONS)
                        JOGADORES[i]["cor"] = COLOR_OPTIONS[cores[i]]
            if e.type == pygame.KEYDOWN:
                for i in range(2):
                    if ativo[i]:
                        if e.key == pygame.K_BACKSPACE:
                            nomes[i] = nomes[i][:-1]
                        elif e.unicode.isalpha():
                            nomes[i] += e.unicode
        for i in range(2):
            JOGADORES[i]["nome"] = nomes[i]

        # Sai do menu apenas se Enter for pressionado e ambos os nomes preenchidos
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN] and all(len(nome.strip()) > 0 for nome in nomes):
            pygame.time.wait(200)  # evita múltiplos enters
            break


def desenhar_jogo(JOGADORES, PALAVRA_EMBARALHADA, TENTATIVA, LOGS, WINNER, TURNO):
    WIN.fill(BLACK)
    cod = FONT.render(PALAVRA_EMBARALHADA, True, GREEN)
    WIN.blit(cod, (WIDTH//2 - cod.get_width()//2, 40))
    jog = JOGADORES[TURNO]
    txt = FONT.render(f"{jog['nome']} >> {TENTATIVA}", True, jog["cor"])
    WIN.blit(txt, (50, 120))
    for i, log in enumerate(LOGS[-8:]):
        WIN.blit(SMALL.render(log, True, WHITE), (50, 200+i*30))
    for i, j in enumerate(JOGADORES):
        score = SMALL.render(f"{j['nome']}: {j['pontos']} pts", True, j['cor'])
        WIN.blit(score, (WIDTH - 320, 30 + i*30))
    if WINNER:
        msg = FONT.render(f"🏆 {WINNER} acertou!", True, WHITE)
        WIN.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT - 60))
    pygame.display.update()
