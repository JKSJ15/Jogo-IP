import pygame
import math
from constantes import LARGURA_TELA, ALTURA_TELA, BRANCO, AMARELO


class MenuPausa:
    def __init__(self):
        # botão de ajustes (engrenagem) no canto superior esquerdo
        self.botao_ajustes = pygame.Rect(8, 7, 36, 36)

        self.opcoes = ["Continuar", "Reiniciar jogo", "Menu principal"]
        self.selecionada = 0
        self.fundo = None          # "foto" do jogo no momento em que pausou
        self.inicio_pausa = 0      # momento (ms) em que o jogo foi pausado

        # Fontes
        self.fonte_titulo = pygame.font.Font(None, 90)
        self.fonte_opcao = pygame.font.Font(None, 40)
        self.fonte_pequena = pygame.font.Font(None, 24)

        # Botões do menu
        self.botoes = []
        largura = 320
        altura = 60
        x = (LARGURA_TELA - largura) // 2
        for i in range(len(self.opcoes)):
            self.botoes.append(pygame.Rect(x, 290 + i * 80, largura, altura))

    # desenha o botão de engrenagem (fica amarelo com o mouse em cima)
    def desenhar_botao(self, tela):
        rect = self.botao_ajustes
        if rect.collidepoint(pygame.mouse.get_pos()):
            cor = AMARELO
        else:
            cor = BRANCO

        pygame.draw.rect(tela, (20, 20, 40), rect, border_radius=8)
        pygame.draw.rect(tela, cor, rect, 2, border_radius=8)

        # engrenagem: 8 dentes em volta de um círculo com furo no meio
        cx, cy = rect.center
        for i in range(8):
            angulo = i * math.pi / 4
            x = cx + math.cos(angulo) * 11
            y = cy + math.sin(angulo) * 11
            pygame.draw.circle(tela, cor, (int(x), int(y)), 3)
        pygame.draw.circle(tela, cor, (cx, cy), 10)
        pygame.draw.circle(tela, (20, 20, 40), (cx, cy), 4)

    # verifica se o jogador apertou ESC ou clicou na engrenagem
    def pediu_pausa(self, eventos):
        for evento in eventos:
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                return True
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if self.botao_ajustes.collidepoint(evento.pos):
                    return True
        return False

    # abre o menu guardando a imagem atual do jogo
    def abrir(self, tela):
        self.fundo = tela.copy()
        self.selecionada = 0
        self.inicio_pausa = pygame.time.get_ticks()

    # quanto tempo (ms) o jogo ficou pausado
    def tempo_pausado(self):
        return pygame.time.get_ticks() - self.inicio_pausa

    # devolve "continuar", "reiniciar" ou "menu" de acordo com a opção selecionada
    def escolher(self):
        if self.selecionada == 0:
            return "continuar"
        elif self.selecionada == 1:
            return "reiniciar"
        return "menu"

    # desenha os botões; o selecionado fica amarelo
    def desenhar_botoes(self, tela):
        for i in range(len(self.opcoes)):
            rect = self.botoes[i]
            if i == self.selecionada:
                cor_fundo = (60, 60, 110)
                cor_borda = AMARELO
            else:
                cor_fundo = (25, 25, 45)
                cor_borda = BRANCO
            pygame.draw.rect(tela, cor_fundo, rect, border_radius=12)
            pygame.draw.rect(tela, cor_borda, rect, 3, border_radius=12)
            imagem = self.fonte_opcao.render(self.opcoes[i], True, cor_borda)
            tela.blit(imagem, imagem.get_rect(center=rect.center))

    # roda o menu de pausa; devolve "", "continuar", "reiniciar" ou "menu"
    def atualizar(self, tela, eventos):
        acao = ""

        # jogo congelado no fundo + camada escura por cima
        if self.fundo is not None:
            tela.blit(self.fundo, (0, 0))
        escurecer = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
        escurecer.fill((0, 0, 0, 170))
        tela.blit(escurecer, (0, 0))

        titulo = self.fonte_titulo.render("PAUSADO", True, AMARELO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA_TELA // 2, 190)))

        self.desenhar_botoes(tela)
        self.desenhar_botao(tela)

        dica = self.fonte_pequena.render(
            "Setas ou W/S para escolher  -  ENTER ou E para confirmar  -  ESC para continuar",
            True, (170, 170, 170)
        )
        tela.blit(dica, dica.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA - 30)))

        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    acao = "continuar"
                elif evento.key == pygame.K_UP or evento.key == pygame.K_w:
                    self.selecionada = (self.selecionada - 1) % len(self.opcoes)
                elif evento.key == pygame.K_DOWN or evento.key == pygame.K_s:
                    self.selecionada = (self.selecionada + 1) % len(self.opcoes)
                elif evento.key == pygame.K_RETURN or evento.key == pygame.K_e:
                    acao = self.escolher()

            # mouse em cima de um botão seleciona ele
            elif evento.type == pygame.MOUSEMOTION:
                for i in range(len(self.opcoes)):
                    if self.botoes[i].collidepoint(evento.pos):
                        self.selecionada = i

            # clique: na engrenagem continua; num botão confirma a opção
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if self.botao_ajustes.collidepoint(evento.pos):
                    acao = "continuar"
                for i in range(len(self.opcoes)):
                    if self.botoes[i].collidepoint(evento.pos):
                        self.selecionada = i
                        acao = self.escolher()

        return acao