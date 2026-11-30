import math
import pygame

class Transicao:
    def __init__(self):
        self.ativa = False
        self.estilo = "pokemon"
        self.fase = "fechando"
        self.congelada = None
        self.inicio = 0
        self.ao_meio = None
        self.dur_fechar = 900
        self.dur_abrir = 500

    def iniciar(self, estilo, ao_meio):
        # Pede uma transição. ao_meio é chamada quando a tela está totalmente coberta.
        if self.ativa:
            return
        self.ativa = True
        self.estilo = estilo
        self.fase = "fechando"
        self.congelada = None
        self.ao_meio = ao_meio
        self.dur_fechar = 1100 if estilo == "batalha" else 800

    def bloqueando(self):
        # True enquanto a tela antiga está sendo coberta (lógica do jogo pausada).
        return self.ativa and self.fase == "fechando" and self.congelada is not None

    def atualizar(self, tela):
        if not self.ativa:
            return

        agora = pygame.time.get_ticks()

        # captura o frame completo (já com jogador, textos etc.) na primeira vez
        if self.fase == "fechando" and self.congelada is None:
            self.congelada = tela.copy()
            self.inicio = agora
            return

        if self.fase == "fechando":
            p = min((agora - self.inicio) / self.dur_fechar, 1)
            tela.blit(self.congelada, (0, 0))
            self._desenhar(tela, p, com_flash=True)
            if p >= 1:
                self.fase = "abrindo"
                self.inicio = agora
                if self.ao_meio:
                    self.ao_meio()
        else:
            p = min((agora - self.inicio) / self.dur_abrir, 1)
            self._desenhar(tela, 1 - p, com_flash=False)
            if p >= 1:
                self.ativa = False
                self.congelada = None

    # p = 0: nada coberto | p = 1: tudo coberto
    def _desenhar(self, tela, p, com_flash):
        if self.estilo == "batalha":
            self._batalha(tela, p, com_flash)
        elif self.estilo == "clarao":
            self._clarao(tela, p)
        else:
            self._iris(tela, p)

    # tela vai ficando branca aos poucos (clarão de vitória) e depois clareia de volta
    def _clarao(self, tela, p):
        largura, altura = tela.get_size()
        cobertura = pygame.Surface((largura, altura))
        cobertura.fill((255, 255, 255))
        cobertura.set_alpha(int(p * 255))
        tela.blit(cobertura, (0, 0))

    def _iris(self, tela, p):
        largura, altura = tela.get_size()
        raio_max = math.hypot(largura / 2, altura / 2)
        raio = int((1 - p) * raio_max)
        cobertura = pygame.Surface((largura, altura), pygame.SRCALPHA)
        cobertura.fill((0, 0, 0, 255))
        if raio > 0:
            pygame.draw.circle(cobertura, (0, 0, 0, 0), (largura // 2, altura // 2), raio)
        tela.blit(cobertura, (0, 0))

    def _batalha(self, tela, p, com_flash):
        largura, altura = tela.get_size()
        parte_flash = 0.4 if com_flash else 0

        # pisca-pisca branco no começo
        if p < parte_flash:
            piscadas = int(p / parte_flash * 6)
            if piscadas % 2 == 0:
                flash = pygame.Surface((largura, altura))
                flash.fill((255, 255, 255))
                flash.set_alpha(200)
                tela.blit(flash, (0, 0))
            return

        # faixas pretas entrando alternadas (esquerda / direita)
        q = (p - parte_flash) / (1 - parte_flash)
        q = q * q * (3 - 2 * q)  # suaviza
        altura_faixa = 40
        for i in range(math.ceil(altura / altura_faixa)):
            y = i * altura_faixa
            larg = int(q * largura) + 1
            if i % 2 == 0:
                pygame.draw.rect(tela, (0, 0, 0), (0, y, larg, altura_faixa))
            else:
                pygame.draw.rect(tela, (0, 0, 0), (largura - larg, y, larg, altura_faixa))