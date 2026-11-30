import pygame
from constantes import DIALOGO_FASE1, DIALOGO_FASE2, DIALOGO_FASE3
from uteis.pegarReacao import pegarReacao
from professores.stefan import Professor as SpriteStefan
from professores.marcio import Treinador35Anos as SpriteMarcio
from professores.nivan import ProfessorJovem as SpriteNivan

# mesma escala das skins do jogador (carregar_skin(indice, 4)), pra ficarem do mesmo tamanho
ESCALA_PROFESSOR = 4

class Professor(pegarReacao):
    # inicialização
    def __init__(self, x, y, nome):
        super().__init__()
        self.x = x
        self.y = y
        self.nome = nome
        self.imagem = self.carregar_skin()

    # escolhe a skin de acordo com o professor
    def carregar_skin(self):
        if self.nome == "STEFAN":
            sprite = SpriteStefan(0, 0, scale=ESCALA_PROFESSOR)
        elif self.nome == "MARCIO":
            sprite = SpriteMarcio(0, 0, scale=ESCALA_PROFESSOR)
        else:
            sprite = SpriteNivan(0, 0, scale=ESCALA_PROFESSOR)
        return sprite.image_right
    
    # diálogos do professor
    def dialogar(self):
        if self.nome == "STEFAN":
            return DIALOGO_FASE1
        elif self.nome == "MARCIO":
            return DIALOGO_FASE2
        elif self.nome == "NAVIN":
            return DIALOGO_FASE3

    # desenhar o professor na tela
    def desenhar(self, tela):
        tela.blit(self.imagem, self.imagem.get_rect(center=(self.x, self.y)))

    # área de colisão do tamanho da skin
    def pegar_reacao(self):
        return self.imagem.get_rect(center=(self.x, self.y))