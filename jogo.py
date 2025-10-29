import pygame
import random
import sys
from interface import desenhar_menu, menu_jogadores, desenhar_jogo
from config import *

LOGS = []
TENTATIVA = ""
TURNO = 0
WINNER = None
JOGADORES = [{"nome": "", "cor": GREEN, "pontos": 0}, {"nome": "", "cor": PURPLE, "pontos": 0}]
PALAVRAS = []
PALAVRA_ATUAL = ""
PALAVRA_EMBARALHADA = ""
TELA = "menu"

def embaralhar(p):
    chars = list(p)
    while True:
        random.shuffle(chars)
        s = ''.join(chars)
        if s != p:
            return s

def tela_vitoria(vencedor):
    WIN.fill(BLACK)
    msg = FONT.render(f"🏆 {vencedor} venceu com 4 pontos!", True, WHITE)
    WIN.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//2 - 50))
    txt = SMALL.render("Pressione ENTER para voltar ao menu", True, GREEN)
    WIN.blit(txt, (WIDTH//2 - txt.get_width()//2, HEIGHT//2 + 10))
    pygame.display.update()
    esperando = True
    while esperando:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN:
                esperando = False

def iniciar_jogo():
    global TENTATIVA, TURNO, WINNER, PALAVRA_ATUAL, PALAVRA_EMBARALHADA, LOGS, JOGADORES, TELA
    while True:
        if TELA == "menu":
            botoes, sair_btn = desenhar_menu()
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                    for btn, modo in botoes:
                        if btn.collidepoint(e.pos):
                            PALAVRAS.clear()
                            PALAVRAS.extend(random.sample(difficulty_words[modo], k=7))
                            LOGS.clear()
                            for j in JOGADORES:
                                j["pontos"] = 0
                            TENTATIVA = ""; TURNO = 0; WINNER = None
                            menu_jogadores(JOGADORES)
                            PALAVRA_ATUAL = PALAVRAS.pop(0)
                            PALAVRA_EMBARALHADA = embaralhar(PALAVRA_ATUAL)
                            TELA = "jogo"
                    if sair_btn.collidepoint(e.pos):
                        pygame.quit(); sys.exit()

        elif TELA == "jogo":
            desenhar_jogo(JOGADORES, PALAVRA_EMBARALHADA, TENTATIVA, LOGS, WINNER, TURNO)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if not WINNER and e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_BACKSPACE:
                        TENTATIVA = TENTATIVA[:-1]
                    elif e.key == pygame.K_RETURN:
                        nome = JOGADORES[TURNO]['nome']
                        LOGS.append(f"{nome} tentou: {TENTATIVA}")
                        if TENTATIVA.lower() == PALAVRA_ATUAL.lower():
                            WINNER = nome
                            JOGADORES[TURNO]["pontos"] += 1
                        else:
                            TURNO = 1 - TURNO
                        TENTATIVA = ""
                    elif e.unicode.isalpha():
                        if len(TENTATIVA) < len(PALAVRA_ATUAL):
                            TENTATIVA += e.unicode
                elif WINNER and e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN:
                    if any(j['pontos'] >= 4 for j in JOGADORES):
                        vencedor = max(JOGADORES, key=lambda j: j['pontos'])['nome']
                        tela_vitoria(vencedor)
                        TELA = "menu"
                        WINNER = None
                        TENTATIVA = ""
                    elif PALAVRAS:
                        TENTATIVA = ""
                        WINNER = None
                        PALAVRA_ATUAL = PALAVRAS.pop(0)
                        PALAVRA_EMBARALHADA = embaralhar(PALAVRA_ATUAL)
                        LOGS.append("-- NOVA PALAVRA --")
                    else:
                        TELA = "menu"
                        WINNER = None
                        TENTATIVA = ""
