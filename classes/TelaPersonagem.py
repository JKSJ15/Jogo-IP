import pygame
import random
import math
from jogadores.skins import SKINS, carregar_skin
from constantes import LARGURA_TELA, ALTURA_TELA, BRANCO, AMARELO


class TelaPersonagem:
    def __init__(self):
        self.selecionada = 0
        self.tempo_inicio = pygame.time.get_ticks()

        # Fontes
        self.fonte_titulo = pygame.font.Font(None, 80)
        self.fonte_subtitulo = pygame.font.Font(None, 32)
        self.fonte_nome = pygame.font.Font(None, 32)
        self.fonte_opcao = pygame.font.Font(None, 40)
        self.fonte_pequena = pygame.font.Font(None, 24)

        # Imagens grandes das skins (direita e esquerda)
        self.imagens = []
        for i in range(len(SKINS)):
            self.imagens.append(carregar_skin(i, 6))

        # Cards das skins, um ao lado do outro
        largura_card = 190
        altura_card = 270
        espaco = 26
        total = len(SKINS) * largura_card + (len(SKINS) - 1) * espaco
        x = (LARGURA_TELA - total) // 2
        self.cards = []
        for i in range(len(SKINS)):
            self.cards.append(pygame.Rect(x + i * (largura_card + espaco), 190, largura_card, altura_card))

        # Botões Voltar e Jogar
        self.botao_voltar = pygame.Rect(LARGURA_TELA // 2 - 230, 520, 200, 60)
        self.botao_jogar = pygame.Rect(LARGURA_TELA // 2 + 30, 520, 200, 60)
        self.botao_mouse = ""  # botão com o mouse em cima: "", "voltar" ou "jogar"

        # Fundo em degradê (igual ao da tela inicial)
        self.fundo = pygame.Surface((LARGURA_TELA, ALTURA_TELA))
        for y in range(ALTURA_TELA):
            t = y / ALTURA_TELA
            cor = (int(10 + 25 * t), int(12 + 8 * t), int(35 + 30 * t))
            pygame.draw.line(self.fundo, cor, (0, y), (LARGURA_TELA, y))

        # Estrelas piscando
        self.estrelas = []
        for i in range(90):
            self.estrelas.append({
                "x": random.randint(0, LARGURA_TELA),
                "y": random.randint(0, ALTURA_TELA),
                "tam": random.randint(1, 3),
                "fase": random.uniform(0, 6.28),
            })

    # índice da skin escolhida
    def skin_escolhida(self):
        return self.selecionada

    def desenhar_estrelas(self, tela, tempo):
        for e in self.estrelas:
            brilho = int(150 + 100 * math.sin(tempo / 400 + e["fase"]))
            pygame.draw.circle(tela, (brilho, brilho, brilho), (e["x"], e["y"]), e["tam"])

    def desenhar_titulo(self, tela, tempo):
        y = 105 + math.sin(tempo / 500) * 5

        sombra = self.fonte_titulo.render("ESCOLHA SEU PERSONAGEM", True, (0, 0, 0))
        tela.blit(sombra, sombra.get_rect(center=(LARGURA_TELA // 2 + 4, y + 4)))
        titulo = self.fonte_titulo.render("ESCOLHA SEU PERSONAGEM", True, AMARELO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA_TELA // 2, y)))

        sub = self.fonte_subtitulo.render("Quem vai encarar o CIn?", True, BRANCO)
        tela.blit(sub, sub.get_rect(center=(LARGURA_TELA // 2, 155)))

    # cards com as 4 skins; a selecionada fica amarela, pulando e virando de lado
    def desenhar_cards(self, tela, tempo):
        for i in range(len(self.cards)):
            rect = self.cards[i]
            selecionado = i == self.selecionada

            if selecionado:
                cor_fundo = (60, 60, 110)
                cor_borda = AMARELO
                crescer = int(6 + math.sin(tempo / 200) * 4)
                rect = rect.inflate(crescer, crescer)
            else:
                cor_fundo = (25, 25, 45)
                cor_borda = BRANCO
            pygame.draw.rect(tela, cor_fundo, rect, border_radius=14)
            pygame.draw.rect(tela, cor_borda, rect, 3, border_radius=14)

            # sombra no "chão" do card
            chao_y = rect.y + 205
            pygame.draw.ellipse(tela, (15, 15, 30), (rect.centerx - 45, chao_y - 8, 90, 16))

            # personagem: o selecionado pula e vira para os dois lados
            direita, esquerda = self.imagens[i]
            imagem = direita
            pulo = 0
            if selecionado:
                pulo = abs(math.sin(tempo / 250)) * 12
                if (tempo // 1200) % 2 == 1:
                    imagem = esquerda
            tela.blit(imagem, imagem.get_rect(midbottom=(rect.centerx, chao_y - pulo)))

            nome = self.fonte_nome.render(SKINS[i][0], True, cor_borda)
            tela.blit(nome, nome.get_rect(center=(rect.centerx, rect.bottom - 32)))

    # botões Voltar e Jogar (Jogar sempre amarelo; o com mouse em cima fica destacado)
    def desenhar_botoes(self, tela):
        botoes = [(self.botao_voltar, "Voltar", "voltar"), (self.botao_jogar, "Jogar", "jogar")]
        for rect, texto, nome in botoes:
            if nome == "jogar" or self.botao_mouse == nome:
                cor_fundo = (60, 60, 110)
                cor_borda = AMARELO
            else:
                cor_fundo = (25, 25, 45)
                cor_borda = BRANCO
            pygame.draw.rect(tela, cor_fundo, rect, border_radius=12)
            pygame.draw.rect(tela, cor_borda, rect, 3, border_radius=12)
            imagem = self.fonte_opcao.render(texto, True, cor_borda)
            tela.blit(imagem, imagem.get_rect(center=rect.center))

        dica = self.fonte_pequena.render(
            "Setas ou A/D para escolher  -  ENTER ou E para jogar  -  clique no personagem", True, (170, 170, 170)
        )
        tela.blit(dica, dica.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA - 30)))

    # roda a tela; devolve "", "jogar" ou "voltar"
    def atualizar(self, tela, eventos):
        acao = ""
        tempo = pygame.time.get_ticks() - self.tempo_inicio

        tela.blit(self.fundo, (0, 0))
        self.desenhar_estrelas(tela, tempo)
        self.desenhar_titulo(tela, tempo)
        self.desenhar_cards(tela, tempo)
        self.desenhar_botoes(tela)

        # espera 0,3 s antes de aceitar comandos, pra não pular a tela sem querer
        if tempo >= 300:
            for evento in eventos:
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_LEFT or evento.key == pygame.K_a:
                        self.selecionada = (self.selecionada - 1) % len(SKINS)
                    elif evento.key == pygame.K_RIGHT or evento.key == pygame.K_d:
                        self.selecionada = (self.selecionada + 1) % len(SKINS)
                    elif evento.key == pygame.K_RETURN or evento.key == pygame.K_e:
                        acao = "jogar"

                # mouse em cima de um botão destaca ele
                elif evento.type == pygame.MOUSEMOTION:
                    self.botao_mouse = ""
                    if self.botao_voltar.collidepoint(evento.pos):
                        self.botao_mouse = "voltar"
                    elif self.botao_jogar.collidepoint(evento.pos):
                        self.botao_mouse = "jogar"

                # clique: escolhe o personagem ou aperta um botão
                elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    for i in range(len(self.cards)):
                        if self.cards[i].collidepoint(evento.pos):
                            self.selecionada = i
                    if self.botao_voltar.collidepoint(evento.pos):
                        acao = "voltar"
                    elif self.botao_jogar.collidepoint(evento.pos):
                        acao = "jogar"

        return acao