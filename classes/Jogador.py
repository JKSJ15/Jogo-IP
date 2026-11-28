import pygame
from constantes import COR_JOGADOR, LARGURA_TELA, ALTURA_TELA
from uteis.pegarReacao import pegarReacao
from jogadores.skins import carregar_skin

class Jogador(pegarReacao):
    # inicialização
    def __init__(self, x, y, velocidade):
        super().__init__()
        self.x = x
        self.y = y
        self.velocidade = velocidade

        # imagens da skin (enquanto não escolher, continua a bolinha)
        self.imagem_direita = None
        self.imagem_esquerda = None
        self.virado_esquerda = False

    # troca a bolinha pela skin escolhida
    def definir_skin(self, indice):
        self.imagem_direita, self.imagem_esquerda = carregar_skin(indice, 3)

    # movimentação do jogador
    def mover(self, teclas):
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            self.virado_esquerda = True
            self.x -= self.velocidade
            if self.x < 0:
                self.x = 0
            elif self.x > LARGURA_TELA:
                self.x = LARGURA_TELA
        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            self.virado_esquerda = False
            self.x += self.velocidade
            if self.x < 0:
                self.x = 0
            elif self.x > LARGURA_TELA:
                self.x = LARGURA_TELA
        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            self.y -= self.velocidade
            if self.y < 0:
                self.y = 0
            elif self.y > ALTURA_TELA:
                self.y = ALTURA_TELA
        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            self.y += self.velocidade
            if self.y < 0:
                self.y = 0
            elif self.y > ALTURA_TELA:
                self.y = ALTURA_TELA

    # desenhar o jogador na tela (a skin escolhida, ou a bolinha se não tiver skin)
    def desenhar(self, tela):
        if self.imagem_direita is None:
            pygame.draw.circle(tela, COR_JOGADOR, (self.x, self.y), 25)
        else:
            if self.virado_esquerda:
                imagem = self.imagem_esquerda
            else:
                imagem = self.imagem_direita
            tela.blit(imagem, imagem.get_rect(center=(self.x, self.y)))

    # área de colisão do tamanho do personagem
    def pegar_reacao(self):
        if self.imagem_direita is None:
            return pygame.Rect(self.x, self.y, 50, 50)
        return self.imagem_direita.get_rect(center=(self.x, self.y))