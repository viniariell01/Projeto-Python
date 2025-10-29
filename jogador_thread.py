import threading
import pygame

class JogadorThread(threading.Thread):
    def __init__(self, index, semaforo_ativo, semaforo_outro, estado):
        super().__init__()
        self.index = index
        self.semaforo_ativo = semaforo_ativo
        self.semaforo_outro = semaforo_outro
        self.estado = estado
        self.daemon = True

    def run(self):
        while True:
            self.semaforo_ativo.acquire()
            while True:
                for e in pygame.event.get():
                    if e.type == pygame.KEYDOWN:
                        if e.key == pygame.K_BACKSPACE:
                            self.estado["tentativa"] = self.estado["tentativa"][:-1]
                        elif e.key == pygame.K_RETURN:
                            nome = self.estado["jogadores"][self.index]["nome"]
                            self.estado["logs"].append(f"{nome} tentou: {self.estado['tentativa']}")
                            if self.estado["tentativa"].lower() == self.estado["palavra"].lower():
                                self.estado["winner"] = nome
                                self.estado["jogadores"][self.index]["pontos"] += 1
                                self.estado["tentativa"] = ""
                                return self.semaforo_ativo.release()
                            else:
                                self.estado["tentativa"] = ""
                                return self.semaforo_outro.release()
                        elif e.unicode.isalpha():
                            if len(self.estado["tentativa"]) < len(self.estado["palavra"]):
                                self.estado["tentativa"] += e.unicode
