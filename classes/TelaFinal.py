import pygame
import random
import math
from constantes import LARGURA_TELA, ALTURA_TELA, BRANCO, AMARELO, VERMELHO

CORES_CONFETE = [(255, 80, 80), (255, 200, 60), (80, 200, 120), (80, 160, 255), (200, 100, 255)]
PALAVRAS_DERROTA = ["BREAK", "NONE", "XOR", "NAND", "NIVAN", "GLOBAL", "CONTINUE"]


class TelaFinal:
    def __init__(self, tipo, info="", estatisticas=None, tempo=0):
        self.tipo = tipo          # Representa a vitoria ou derrota do jogador
        self.info = info
        self.tempo = tempo        # duração da partida em milissegundos
        self.etapa = "resumo"
        self.opcoes = ["Continue"]
        self.selecionada = 0
        self.tempo_inicio = pygame.time.get_ticks()

        # Estatísticas da partida
        self.estatisticas = estatisticas or {}

        # Fontes
        self.fonte_titulo = pygame.font.Font(None, 100)
        self.fonte_texto = pygame.font.Font(None, 34)
        self.fonte_opcao = pygame.font.Font(None, 40)
        self.fonte_pequena = pygame.font.Font(None, 24)
        self.fonte_resumo = pygame.font.Font(None, 28)

        # Botões
        self.botoes = []
        largura = 320
        altura = 60
        x = (LARGURA_TELA - largura) // 2
        for i in range(3):
            self.botoes.append(pygame.Rect(x, 470 + i * 70, largura, altura))
        self.botoes[0].y = 540

        # Partículas: confetes na vitória, palavras proibidas caindo na derrota
        if self.tipo == "vitoria":
            quantidade = 80
        else:
            quantidade = 25
        self.particulas = []
        for i in range(quantidade):
            self.particulas.append(self.criar_particula(random.randint(-ALTURA_TELA, ALTURA_TELA)))

    # cria uma partícula na altura y
    def criar_particula(self, y):
        particula = {
            "x": random.randint(0, LARGURA_TELA),
            "y": y,
            "vel": random.uniform(1.5, 4),
            "balanco": random.uniform(0, 6.28),
        }
        if self.tipo == "vitoria":
            particula["cor"] = random.choice(CORES_CONFETE)
            particula["tam"] = random.randint(6, 12)
        else:
            particula["texto"] = random.choice(PALAVRAS_DERROTA)
        return particula

    # move e desenha as partículas
    def atualizar_particulas(self, tela):
        for p in self.particulas:
            p["y"] += p["vel"]
            p["balanco"] += 0.05
            x = p["x"] + math.sin(p["balanco"]) * 15

            if self.tipo == "vitoria":
                pygame.draw.rect(tela, p["cor"], (x, p["y"], p["tam"], p["tam"] // 2))
            else:
                imagem = self.fonte_pequena.render(p["texto"], True, (110, 55, 60))
                tela.blit(imagem, (x, p["y"]))

            # saiu por baixo: volta lá pra cima
            if p["y"] > ALTURA_TELA:
                p["y"] = random.randint(-100, -20)
                p["x"] = random.randint(0, LARGURA_TELA)

    # título pulsando + subtítulo
    def desenhar_titulo(self, tela, tempo):
        if self.tipo == "vitoria":
            texto = "APROVADO!"
            cor = AMARELO
            subtitulo = "Parabéns! Você sobreviveu ao CIn!"
        else:
            texto = "REPROVADO!"
            cor = VERMELHO
            subtitulo = "Você ficará para sempre no CIn..."

        escala = 1 + math.sin(tempo / 250) * 0.06
        imagem = self.fonte_titulo.render(texto, True, cor)
        imagem = pygame.transform.rotozoom(imagem, 0, escala)
        tela.blit(imagem, imagem.get_rect(center=(LARGURA_TELA // 2, 170)))

        sub = self.fonte_texto.render(subtitulo, True, BRANCO)
        tela.blit(sub, sub.get_rect(center=(LARGURA_TELA // 2, 260)))

        if self.info != "":
            info = self.fonte_texto.render(self.info, True, (200, 200, 200))
            tela.blit(info, info.get_rect(center=(LARGURA_TELA // 2, 305)))

        # tempo total da partida no formato MM:SS
        if self.tempo > 0:
            segundos_totais = self.tempo // 1000
            minutos = segundos_totais // 60
            segundos = segundos_totais % 60
            texto_tempo = f"Tempo: {minutos:02d}:{segundos:02d}"
            imagem_tempo = self.fonte_texto.render(texto_tempo, True, AMARELO)
            tela.blit(imagem_tempo, imagem_tempo.get_rect(center=(LARGURA_TELA // 2, 340)))

    # exibe as estatísticas acumuladas durante a partida
    def desenhar_resumo(self, tela):
        titulo = self.fonte_texto.render("Resumo da jornada", True, BRANCO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA_TELA // 2, 380)))

        itens = [
            ("Palavras permitidas", "palavras_permitidas"),
            ("Palavras proibidas", "palavras_proibidas"),
            ("Corações", "coracoes"),
            ("Raios", "raios"),
            ("Relógios", "relogios"),
            ("Sapatos", "sapatos"),
        ]

        posicoes_x = [LARGURA_TELA // 2 - 150, LARGURA_TELA // 2 + 150]
        for i, (nome, chave) in enumerate(itens):
            coluna = i % 2
            linha = i // 2
            valor = self.estatisticas.get(chave, 0)
            texto = self.fonte_pequena.render(f"{nome}: {valor}", True, BRANCO)
            texto_rect = texto.get_rect(center=(posicoes_x[coluna], 420 + linha * 32))
            tela.blit(texto, texto_rect)

    # botões; o selecionado fica amarelo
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

        dica = self.fonte_pequena.render(
            "Setas ou W/S para escolher  -  ENTER ou E para confirmar", True, (170, 170, 170)
        )
        tela.blit(dica, dica.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA - 30)))

    # controla a passagem do resumo para o menu e as opções finais
    def escolher(self):
        if self.etapa == "resumo":
            self.etapa = "menu"
            self.opcoes = ["Jogar de novo", "Menu principal", "Sair"]
            self.botoes[0].y = 470
            self.selecionada = 0
            self.tempo_inicio = pygame.time.get_ticks()
            return ""

        if self.selecionada == 0:
            return "reiniciar"
        elif self.selecionada == 1:
            return "menu"
        return "sair"

    # roda a tela final; devolve "", "reiniciar" ou "sair"
    def atualizar(self, tela, eventos):
        acao = ""
        tempo = pygame.time.get_ticks() - self.tempo_inicio

        if self.tipo == "vitoria":
            tela.fill((15, 25, 60))
        else:
            tela.fill((40, 10, 15))

        self.atualizar_particulas(tela)
        self.desenhar_titulo(tela, tempo)

        if self.etapa == "resumo":
            self.desenhar_resumo(tela)

        self.desenhar_botoes(tela)

        # espera 0,8 s antes de aceitar comandos, pra ninguém confirmar sem querer
        if tempo >= 800:
            for evento in eventos:
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_UP or evento.key == pygame.K_w:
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

                # clique com o botão esquerdo confirma
                elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    for i in range(len(self.opcoes)):
                        if self.botoes[i].collidepoint(evento.pos):
                            self.selecionada = i
                            acao = self.escolher()

        return acao
