import pygame
import random
import math
from constantes import LARGURA_TELA, ALTURA_TELA
from estilo.coletaveis.raio import desenhar_raio
from uteis.pegarReacao import pegarReacao

AMARELO = (255, 220, 0)

class ItemRaio(pegarReacao):
    def __init__(self, velocidade):
        super().__init__()
        self.velocidade = velocidade
        self.tamanho = 40

        self.x = random.randint(0, LARGURA_TELA - self.tamanho)
        self.y = -self.tamanho

    # movimentação do item
    def mover(self):
        self.y += self.velocidade

    # verifica se o item já passou do fim da tela
    def saiu_da_tela(self):
        return self.y > ALTURA_TELA

    # desenhando o item: só o raio, com borda escura, pulsando
    def desenhar(self, tela):
        centro_x = self.x + self.tamanho // 2
        centro_y = self.y + self.tamanho // 2

        # o raio aumenta e diminui um pouquinho pra chamar atenção
        pulso = int(math.sin(pygame.time.get_ticks() / 150) * 2)
        tamanho_raio = 32 + pulso
        x_raio = centro_x - tamanho_raio // 2
        y_raio = centro_y - tamanho_raio // 2

        # borda escura (um raio um pouco maior por trás)
        borda = 4
        desenhar_raio(tela, x_raio - borda, y_raio - borda, tamanho_raio + 2 * borda, (40, 35, 10))

        desenhar_raio(tela, x_raio, y_raio, tamanho_raio, AMARELO)

    # área de colisão do item
    def pegar_reacao(self):
        return pygame.Rect(self.x, self.y, self.tamanho, self.tamanho)