import pygame
import random
from uteis.colisao import checar_colisao
from estilo.coletaveis.coracao import desenhar_coracao
from classes.Letras import Letra
from itens.ItemCoracao import ItemCoracao
from itens.ItemSapato import ItemSapato
from itens.ItemRaio import ItemRaio
from itens.ItemRelogio import ItemRelogio
from classes.Cenario import Cenario
from classes.Professor import Professor
from classes.Porta import Porta
from classes.BaseDesafio import criar_desafio_por_fase
from constantes import (VEL_LETRA_FASE1, VEL_LETRA_FASE2, VEL_LETRA_FASE3, PALAVRAS_FASE1, PALAVRAS_FASE2,
    PALAVRAS_FASE3, PROIBIDAS_FASE1, PROIBIDAS_FASE2, PROIBIDAS_FASE3, CHANCE_PROIBIDA, CHANCE_CORACAO,CHANCE_SAPATO, CHANCE_RAIO, CHANCE_RELOGIO,
    DURACAO_LENTIDAO, FATOR_LENTIDAO, DURACAO_RAPIDEZ, FATOR_RAPIDEZ, DURACAO_RELOGIO, FATOR_RELOGIO, VIDAS_MAXIMAS, VIDAS_INICIAIS,
    VERMELHO, CINZA, REINICIOS, INTERVALO_SPAWS, VEL_JOGADOR, DIALOGO_POS_FASE1, DIALOGO_POS_FASE2, DIALOGO_POS_FASE3
)

class Fase:
    def __init__(self, numero_fase, estatisticas=None, audio=None, transicao=None):
        self.numero_fase = numero_fase
        self.audio = audio
        self.transicao = transicao

        # Estatísticas acumuladas durante a partida
        self.estatisticas = estatisticas if estatisticas is not None else {
            "palavras_permitidas": 0,
            "palavras_proibidas": 0,
            "coracoes": 0,
            "raios": 0,
            "relogios": 0,
            "sapatos": 0,
        }
        self.frases_coletadas = 0
        self.vidas_inicio = VIDAS_INICIAIS   # vidas com que a fase começou
        self.vidas = self.vidas_inicio
        self.reinicios = REINICIOS
        self.letras = []
        self.coracoes = []
        self.sapatos = []
        self.raios = []
        self.relogios = []
        self.fim_lentidao = 0
        self.fim_efeito_queda = 0
        self.fator_queda = 1
        self.velocidade_original = VEL_JOGADOR
        self.texto_aviso = ""
        self.tempo_aviso = 0
        self.ultimo_spawn = 0
        self.intervalo_spawn = INTERVALO_SPAWS
        self.cenario = Cenario()
        self.porta = Porta()
        self.ocultar_jogador = False
        self.desafio_ui = None

        # Configuração de cada fase
        if numero_fase == 1:
            self.meta_fase = 10
            self.velocidade_letras = VEL_LETRA_FASE1
            self.palavras = PALAVRAS_FASE1
            self.palavras_proibidas = PROIBIDAS_FASE1
            self.nome_sala = "E2"
            self.professor = Professor(480, 350, "STEFAN")
            self.dialogo_pos_fase = DIALOGO_POS_FASE1

        elif numero_fase == 2:
            self.meta_fase = 20
            self.velocidade_letras = VEL_LETRA_FASE2
            self.palavras = PALAVRAS_FASE2
            self.palavras_proibidas = PROIBIDAS_FASE2
            self.nome_sala = "Grad5"
            self.professor = Professor(480, 350, "MARCIO")
            self.dialogo_pos_fase = DIALOGO_POS_FASE2

        else:
            self.meta_fase = 30
            self.velocidade_letras = VEL_LETRA_FASE3
            self.palavras = PALAVRAS_FASE3
            self.palavras_proibidas = PROIBIDAS_FASE3
            self.nome_sala = "E1"
            self.professor = Professor(480, 350, "NAVIN")
            self.dialogo_pos_fase = DIALOGO_POS_FASE3

        # Controle dos estados
        self.estado = "entrada"
        self.tempo_entrada = pygame.time.get_ticks()
        self.dialogos = []
        self.indice_dialogo = 0
        self.inicio_fala = 0        # momento (ms) em que a fala atual começou a ser digitada
        self.vel_digitacao = 30     # ms por letra (menor = mais rápido)

        # Fontes
        self.fonte = pygame.font.Font(None, 30)
        self.fonte_pequena = pygame.font.Font(None, 24)

    # ativa a interface específica da fase ao entrar no desafio
    def entrar_desafio(self, tela):
        self.estado = "desafio"
        if self.desafio_ui is None:
            self.desafio_ui = criar_desafio_por_fase(
                self.numero_fase,
                tela.get_width(),
                tela.get_height(),
            )

    # remove a interface do desafio para voltar à sala normal
    def sair_desafio(self):
        self.desafio_ui = None

    # obtem nome do professor para usar nas falas
    def obter_nome_professor(self):
        return (
            getattr(self.professor, "nome", None)
            or getattr(self.professor, "name", None)
            or "Professor"
        )

    # escreve fala dos professores
    def desenhar_fala_professor(self, tela, texto):
        largura = 700
        altura = 100
        x = (tela.get_width() - largura) // 2
        y = tela.get_height() - altura - 25

        self.desenhar_texto_com_fundo(
            tela,
            self.obter_nome_professor(),
            self.fonte_pequena,
            x,
            y - 42,
            cor_texto=(255, 220, 100)
        )
        self.desenhar_caixa(tela, texto, self.caracteres_visiveis())

    # começa a digitar a fala atual do zero
    def iniciar_fala(self):
        self.inicio_fala = pygame.time.get_ticks()

    def caracteres_visiveis(self):
        return (pygame.time.get_ticks() - self.inicio_fala) // self.vel_digitacao

    # verifica se a fala atual já foi toda digitada
    def fala_completa(self):
        return self.caracteres_visiveis() >= len(self.dialogos[self.indice_dialogo])

    def completar_fala(self):
        texto = self.dialogos[self.indice_dialogo]
        self.inicio_fala = pygame.time.get_ticks() - len(texto) * self.vel_digitacao

    # reinicia a fase
    def reiniciar(self, vidas=None):
        if vidas is not None:
            self.vidas_inicio = vidas
        self.sair_desafio()
        self.estado = "entrada"
        self.tempo_entrada = pygame.time.get_ticks()
        self.frases_coletadas = 0
        self.vidas = self.vidas_inicio
        self.letras = []
        self.coracoes = []
        self.sapatos = []
        self.raios = []
        self.relogios = []
        self.fim_efeito_queda = 0
        self.texto_aviso = ""
        self.dialogos = []
        self.indice_dialogo = 0
        self.ultimo_spawn = pygame.time.get_ticks()

    # empurra os tempos da fase para frente, para a pausa não "gastar" timers nem efeitos
    def compensar_pausa(self, duracao):
        self.tempo_entrada += duracao
        self.inicio_fala += duracao
        self.ultimo_spawn += duracao
        self.tempo_aviso += duracao
        self.fim_lentidao += duracao
        self.fim_efeito_queda += duracao

    # desenha texto na tela
    def desenhar_texto(self, tela, texto, fonte, x, y, cor=(255, 255, 255)):
        imagem = fonte.render(texto, True, cor)
        tela.blit(imagem, (x, y))

    # desenha texto com um retângulo de fundo atrás
    def desenhar_texto_com_fundo(self, tela, texto, fonte, x, y, cor_texto=(255, 255, 255),
                                 cor_fundo=(20, 20, 40), margem=10):
        imagem = fonte.render(texto, True, cor_texto)
        fundo = pygame.Rect(x - margem, y - margem,
                            imagem.get_width() + margem * 2,
                            imagem.get_height() + margem * 2)
        pygame.draw.rect(tela, cor_fundo, fundo, border_radius=8)
        pygame.draw.rect(tela, (255, 255, 255), fundo, 2, border_radius=8)
        tela.blit(imagem, (x, y))

    # pra fazer as palavras do dialogo caberem no retângulo, no fundo
    def quebrar_texto(self, texto, fonte, largura_max):
        palavras = texto.split(" ")
        linhas = []
        linha_atual = ""
        for palavra in palavras:
            if linha_atual == "":
                teste = palavra
            else:
                teste = linha_atual + " " + palavra

            if fonte.size(teste)[0] <= largura_max:
                linha_atual = teste
            else:
                if linha_atual:
                    linhas.append(linha_atual)
                linha_atual = palavra
        if linha_atual:
            linhas.append(linha_atual)
        return linhas

    # desenha caixa de texto
    def desenhar_caixa(self, tela, texto, limite=None):
        largura = 700
        altura = 100
        x = (tela.get_width() - largura) // 2
        y = tela.get_height() - altura - 25
        pygame.draw.rect(tela, (20, 20, 40), (x, y, largura, altura), border_radius=10)
        pygame.draw.rect(tela, (255, 255, 255), (x, y, largura, altura), 3, border_radius=10)
        linhas = self.quebrar_texto(texto, self.fonte, largura - 40)
        restante = limite
        for i, linha in enumerate(linhas):
            # se tem limite, mostra só as letras que já foram "digitadas"
            if restante is not None:
                parte = linha[:restante]
                restante = max(0, restante - len(linha) - 1)  # -1 por causa do espaço entre as linhas
                linha = parte
            self.desenhar_texto(tela, linha, self.fonte, x + 20, y + 15 + i * self.fonte.get_linesize())
        # "Pressione E" só aparece quando a fala terminou de ser digitada
        if limite is None or limite >= len(texto):
            self.desenhar_texto(tela, "Pressione E", self.fonte_pequena, x + largura - 140, y + 70, (255, 220, 100))

    # desenha nome da tela ao iniciar
    def desenhar_nome_sala(self, tela):
        largura = 400
        altura = 60
        x = (tela.get_width() - largura) // 2
        y = 80
        pygame.draw.rect(tela, (20, 20, 40), (x, y, largura, altura), border_radius=10)
        pygame.draw.rect(tela, (255, 255, 255), (x, y, largura, altura), 2, border_radius=10)
        texto = self.fonte.render(self.nome_sala, True, (255, 255, 255))
        tela.blit(texto, texto.get_rect(center=(tela.get_width() // 2, y + altura // 2)))

    # desenha a barra do topo: contador de palavras + corações
    def desenhar_hud(self, tela):
        # fundo da barra
        pygame.draw.rect(tela, (20, 20, 40), (0, 0, tela.get_width(), 50))

        # contador de palavras coletadas
        texto = f"Palavras: {self.frases_coletadas}/{self.meta_fase}"
        self.desenhar_texto(tela, texto, self.fonte, 60, 15)

        # corações: vermelho = vida que ainda tem, cinza = vida perdida
        x_inicial = tela.get_width() - 40 * VIDAS_INICIAIS - 20
        for i in range(VIDAS_INICIAIS):
            if i < self.vidas:
                cor = VERMELHO
            else:
                cor = CINZA
            desenhar_coracao(tela, x_inicial + i * 40, 12, 28, cor)

    # move um coletável; se raio/relógio estiver ativo, a queda muda de velocidade
    def mover_coletavel(self, coletavel, tempo_atual):
        if tempo_atual < self.fim_efeito_queda:
            vel = coletavel.velocidade
            coletavel.velocidade = vel * self.fator_queda
            coletavel.mover()
            coletavel.velocidade = vel
        else:
            coletavel.mover()

    # inicia desafio
    def iniciar_desafio(self):
        self.estado = "desafio"
        self.letras = []
        self.coracoes = []
        self.sapatos = []
        self.raios = []
        self.relogios = []
        self.fim_efeito_queda = 0
        self.texto_aviso = ""
        self.frases_coletadas = 0
        self.vidas = self.vidas_inicio
        self.ultimo_spawn = pygame.time.get_ticks()

    # inicio da fase
    def iniciar(self, tela, teclas, jogador, eventos):
        avancar = False
        tela.fill((0, 0, 0))

        # garante que ao sair do desafio a UI especial seja removida
        if self.estado != "desafio" and self.desafio_ui is not None:
            self.sair_desafio()

        # se saiu do desafio (derrota, fase concluída...), a velocidade volta ao normal
        if self.estado != "desafio" and self.velocidade_original is not None:
            jogador.velocidade = self.velocidade_original
            self.velocidade_original = None
            self.sapatos = []
            self.raios = []
            self.relogios = []
            self.fim_efeito_queda = 0

        # Desenhar cenário normal fora do desafio e atualizar a hitbox da porta
        if self.estado != "desafio":
            self.cenario.desenhar(self.numero_fase, tela)
        self.porta.definir_area(self.cenario.porta_rect)

        # Verificar se E ou Q foi pressionado
        pressionou_e = any(evento.type == pygame.KEYDOWN and evento.key == pygame.K_e for evento in eventos)
        pressionou_q = any(evento.type == pygame.KEYDOWN and evento.key == pygame.K_q for evento in eventos)

        # ESTADO 1: ENTRADA
        if self.estado == "entrada":
            self.desenhar_nome_sala(tela)
            tempo_atual = pygame.time.get_ticks()
            if tempo_atual - self.tempo_entrada >= 2000:
                self.estado = "exploracao"

        # ESTADO 2: EXPLORAÇÃO
        elif self.estado == "exploracao":
            jogador.mover(teclas)
            self.professor.desenhar(tela)
            if checar_colisao(jogador, self.professor):
                self.desenhar_texto_com_fundo(tela, "Pressione E para conversar", self.fonte, 350, 550, (255, 255, 0))
                if pressionou_e:
                    if self.audio is not None:
                        self.audio.dialogo.play()
                    self.dialogos = self.professor.dialogar()

                    # Garante que o diálogo seja uma lista
                    if isinstance(self.dialogos, str):
                        self.dialogos = [self.dialogos]

                    self.indice_dialogo = 0
                    self.iniciar_fala()
                    self.estado = "dialogo"

        # ESTADO 3: DIÁLOGO
        elif self.estado == "dialogo":
            self.professor.desenhar(tela)
            if self.indice_dialogo < len(self.dialogos):
                self.desenhar_fala_professor(tela, self.dialogos[self.indice_dialogo])
                if pressionou_e and not self.fala_completa():
                    self.completar_fala()
                elif pressionou_e:
                    if self.audio is not None:
                        self.audio.dialogo.play()
                    self.indice_dialogo += 1
                    self.iniciar_fala()
                    # Verifica se terminou todas as falas
                    if self.indice_dialogo >= len(self.dialogos):
                        if self.audio is not None:
                            self.audio.transicao.play()
                        # transição estilo início de batalha antes do desafio
                        if self.transicao is not None:
                            self.transicao.iniciar("batalha", lambda: self.entrar_desafio(tela))
                        else:
                            self.entrar_desafio(tela)

        # ESTADO 4: DESAFIO
        elif self.estado == "desafio":
            if self.desafio_ui is None:
                self.entrar_desafio(tela)
            self.desafio_ui.desenhar(tela, eventos, teclas)

            jogador.mover(teclas)
            tempo_atual = pygame.time.get_ticks()

            # Gerar palavras, coração, sapato, raio ou relógio aleatoriamente
            if tempo_atual - self.ultimo_spawn >= self.intervalo_spawn:
                sorteio = random.random()
                limite = CHANCE_CORACAO
                if sorteio < limite:
                    self.coracoes.append(ItemCoracao(self.velocidade_letras))
                elif sorteio < (limite := limite + CHANCE_SAPATO):
                    self.sapatos.append(ItemSapato(self.velocidade_letras))
                elif sorteio < (limite := limite + CHANCE_RAIO):
                    self.raios.append(ItemRaio(self.velocidade_letras))
                elif sorteio < (limite := limite + CHANCE_RELOGIO):
                    self.relogios.append(ItemRelogio(self.velocidade_letras))
                elif sorteio < (limite := limite + CHANCE_PROIBIDA):
                    palavra = random.choice(self.palavras_proibidas)
                    self.letras.append(Letra(self.velocidade_letras, palavra, True))
                else:
                    palavra = random.choice(self.palavras)
                    self.letras.append(Letra(self.velocidade_letras, palavra, False))
                self.ultimo_spawn = tempo_atual

            # Movimentação e coleta das palavras
            for letra in self.letras[:]:
                if self.estado != "desafio":
                    continue

                self.mover_coletavel(letra, tempo_atual)
                letra.desenhar(tela)

                if checar_colisao(jogador, letra):
                    self.letras.remove(letra)

                    if letra.proibida:
                        # pegou palavra proibida: perde 1 vida
                        self.estatisticas["palavras_proibidas"] += 1
                        self.vidas -= 1

                        if self.audio is not None:
                            if self.vidas <= 0:
                                self.audio.sem_vida.play()
                            else:
                                self.audio.proibida.play()

                        if self.vidas <= 0:
                            self.sair_desafio()
                            self.estado = "derrota"
                    else:
                        # pegou palavra permitida: conta ponto
                        self.estatisticas["palavras_permitidas"] += 1
                        if self.audio is not None:
                            self.audio.permitida.play()
                        self.frases_coletadas += 1
                        if self.frases_coletadas >= self.meta_fase:
                            # o que acontece quando termina o desafio (roda no meio da transição)
                            def terminar_desafio():
                                if isinstance(self.dialogo_pos_fase, list):
                                    self.dialogos = list(self.dialogo_pos_fase)
                                else:
                                    self.dialogos = [self.dialogo_pos_fase]

                                self.indice_dialogo = 0
                                self.iniciar_fala()
                                self.ocultar_jogador = True
                                self.sair_desafio()
                                self.estado = "dialogo pos fase"
                                self.letras = []
                                self.coracoes = []
                                self.sapatos = []
                                self.raios = []
                                self.relogios = []
                                self.ultimo_spawn = pygame.time.get_ticks()

                            # transição de vitória (clarão branco) antes do diálogo pós-fase
                            if self.audio is not None:
                                self.audio.vitoria_fase.play()
                            if self.transicao is not None:
                                self.transicao.iniciar("clarao", terminar_desafio)
                            else:
                                terminar_desafio()

                # palavra chegou no chão sem ninguém pegar: some
                elif letra.saiu_da_tela():
                    self.letras.remove(letra)

            # Movimentação e coleta dos corações
            for coracao in self.coracoes[:]:
                if self.estado != "desafio":
                    continue

                self.mover_coletavel(coracao, tempo_atual)
                coracao.desenhar(tela)

                if checar_colisao(jogador, coracao):
                    self.coracoes.remove(coracao)
                    self.estatisticas["coracoes"] += 1
                    if self.audio is not None:
                        self.audio.coracao.play()
                    # só ganha vida se tiver menos que o máximo (1 ou 2 vidas)
                    if self.vidas < VIDAS_MAXIMAS:
                        self.vidas += 1
                        self.texto_aviso = "+1 vida!"
                    else:
                        self.texto_aviso = "Vida cheia!"
                    self.tempo_aviso = tempo_atual

                # coração chegou no chão sem ninguém pegar: some
                elif coracao.saiu_da_tela():
                    self.coracoes.remove(coracao)

            # Movimentação e coleta dos sapatos (deixam o jogador lento)
            for sapato in self.sapatos[:]:
                if self.estado != "desafio":
                    continue

                self.mover_coletavel(sapato, tempo_atual)
                sapato.desenhar(tela)

                if checar_colisao(jogador, sapato):
                    self.sapatos.remove(sapato)
                    self.estatisticas["sapatos"] += 1
                    if self.audio is not None:
                        self.audio.sapato.play()

                    # guarda a velocidade normal só uma vez (para não acumular lentidão)
                    if self.velocidade_original is None:
                        self.velocidade_original = jogador.velocidade
                        jogador.velocidade = jogador.velocidade * FATOR_LENTIDAO

                    # pegar outro sapato renova o tempo
                    self.fim_lentidao = tempo_atual + DURACAO_LENTIDAO
                    self.texto_aviso = "Lento!"
                    self.tempo_aviso = tempo_atual

                # sapato chegou no chão sem ninguém pegar: some
                elif sapato.saiu_da_tela():
                    self.sapatos.remove(sapato)

            # Movimentação e coleta dos raios (letras caem mais rápido)
            for raio in self.raios[:]:
                if self.estado != "desafio":
                    continue

                self.mover_coletavel(raio, tempo_atual)
                raio.desenhar(tela)

                if checar_colisao(jogador, raio):
                    self.raios.remove(raio)
                    self.estatisticas["raios"] += 1
                    if self.audio is not None:
                        self.audio.raio.play()

                    self.fator_queda = FATOR_RAPIDEZ
                    self.fim_efeito_queda = tempo_atual + DURACAO_RAPIDEZ
                    self.texto_aviso = "Coletáveis rápidos!"
                    self.tempo_aviso = tempo_atual

                # raio chegou no chão sem ninguém pegar: some
                elif raio.saiu_da_tela():
                    self.raios.remove(raio)

            # Movimentação e coleta dos relógios (letras caem mais devagar)
            for relogio in self.relogios[:]:
                if self.estado != "desafio":
                    continue

                self.mover_coletavel(relogio, tempo_atual)
                relogio.desenhar(tela)

                if checar_colisao(jogador, relogio):
                    self.relogios.remove(relogio)
                    self.estatisticas["relogios"] += 1
                    if self.audio is not None:
                        self.audio.relogio.play()
                    self.fator_queda = FATOR_RELOGIO
                    self.fim_efeito_queda = tempo_atual + DURACAO_RELOGIO
                    self.texto_aviso = "Coletáveis lentos!"
                    self.tempo_aviso = tempo_atual

                # relógio chegou no chão sem ninguém pegar: some
                elif relogio.saiu_da_tela():
                    self.relogios.remove(relogio)

            # acabou o tempo da lentidão, volta ao normal
            if self.velocidade_original is not None and tempo_atual >= self.fim_lentidao:
                jogador.velocidade = self.velocidade_original
                self.velocidade_original = None

            self.desenhar_hud(tela)

            # aviso embaixo dos corações do HUD por 1 segundo
            if self.texto_aviso != "" and tempo_atual - self.tempo_aviso < 1000:
                self.desenhar_texto(tela, self.texto_aviso, self.fonte, tela.get_width() - 190, 60, (255, 120, 120))

        # ESTADO 5: DIÁLOGO PÓS FASE
        elif self.estado == "dialogo pos fase":
            self.professor.desenhar(tela)

            if self.indice_dialogo < len(self.dialogos):
                self.desenhar_fala_professor(tela, self.dialogos[self.indice_dialogo])
                if pressionou_e and not self.fala_completa():
                    self.completar_fala()
                elif pressionou_e:
                    if self.audio is not None:
                        self.audio.dialogo.play()
                    self.indice_dialogo += 1
                    self.iniciar_fala()

                    if self.indice_dialogo >= len(self.dialogos):
                        self.dialogos = []
                        self.indice_dialogo = 0
                        self.ocultar_jogador = False
                        self.estado = "concluida"
            else:
                self.ocultar_jogador = False
                self.estado = "concluida"

        # ESTADO 6: FASE CONCLUÍDA
        elif self.estado == "concluida":
            jogador.mover(teclas)
            self.porta.desenhar(tela, True)
            self.desenhar_texto_com_fundo(
                tela,
                "Fase concluída! Vá até a porta para continuar.",
                self.fonte,
                150,
                70,
                (0, 255, 0)
            )
            if checar_colisao(jogador, self.porta):
                avancar = True

        # ESTADO 6: DERROTA (acabaram as vidas)
        elif self.estado == "derrota":
            self.desenhar_hud(tela)
            self.desenhar_caixa(tela, "Você perdeu todas as vidas! (Q-sair, E-reiniciar)")

            if pressionou_e:
                if self.reinicios > 0:
                    self.reinicios -= 1
                    self.estado = "reiniciando"
                else:
                    self.estado = "morte"

            elif pressionou_q:
                self.estado = "morte"

        # ESTADO 7: REINICIANDO (usou reinicio)
        elif self.estado == "reiniciando":
            self.desenhar_hud(tela)
            self.desenhar_caixa(tela, f"Você possui {self.reinicios} reinícios restantes!")
            if pressionou_e:
                if self.audio is not None:
                    self.audio.transicao.play()
                def recomecar():
                    self.iniciar_desafio()
                    self.entrar_desafio(tela)
                # transição estilo início de batalha também ao reiniciar o desafio
                if self.transicao is not None:
                    self.transicao.iniciar("batalha", recomecar)
                else:
                    recomecar()

        # ESTADO 8: MORTE (sem mais reinícios)
        elif self.estado == "morte":
            self.desenhar_caixa(tela, "Você perdeu todas as vidas e reinícios! Jogo encerrado!")

            if pressionou_e:
                self.desenhar_caixa(tela, "Reprovação! Você ficará para sempre no CIn.")
                self.estado = "exploracao"
                self.frases_coletadas = 0
                self.vidas = self.vidas_inicio
                self.reinicios = REINICIOS

        # Desenhar jogador por último (exceto durante o diálogo pós-fase)
        if not self.ocultar_jogador and self.estado != "dialogo pos fase":
            jogador.desenhar(tela)
        return avancar