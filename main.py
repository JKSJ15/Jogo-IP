import pygame
from classes.Jogador import Jogador
from classes.Porta import Porta
from classes.Fase import Fase
from classes.TelaFinal import TelaFinal
from classes.TelaInicial import TelaInicial
from classes.TelaPersonagem import TelaPersonagem
from classes.Transicao import Transicao
from uteis.colisao import checar_colisao
from uteis.audio import Audio
from constantes import (
    LARGURA_TELA,
    ALTURA_TELA,
    FPS,
    VEL_JOGADOR,
    X_JOGADOR,
    Y_JOGADOR
)

def main():
    # Inicializa e configura o pygame
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load("assets/sons/fundo.mp3")
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

    # Carrega os efeitos sonoros
    audio = Audio()

    # SCALED + vsync: a tela só é mostrada quando o frame está completo (evita rastros/piscadas)
    try:
        tela = pygame.display.set_mode(
            (LARGURA_TELA, ALTURA_TELA), pygame.SCALED, vsync=1
        )
    except pygame.error:
        tela = pygame.display.set_mode(
            (LARGURA_TELA, ALTURA_TELA)
        )
    pygame.display.set_caption("Vamos CinBora")
    clock = pygame.time.Clock()

    # Gerenciador de transições
    transicao = Transicao()

    # Instanciando objetos do jogo
    # Jogador
    jogador = Jogador(
        X_JOGADOR,
        Y_JOGADOR,
        VEL_JOGADOR
    )

    # Estatísticas da partida
    estatisticas = {
        "palavras_permitidas": 0,
        "palavras_proibidas": 0,
        "coracoes": 0,
        "raios": 0,
        "relogios": 0,
        "sapatos": 0
    }

    # Fases
    fase1 = Fase(1, estatisticas, audio, transicao)
    fase2 = Fase(2, estatisticas, audio, transicao)
    fase3 = Fase(3, estatisticas, audio, transicao)

    # variáveis de controle
    fase_atual = fase1
    rodando = True
    estado_jogo = "inicio"
    tela_inicial = TelaInicial()
    tela_final = TelaFinal("vitoria")
    voltar_musica = False
    musica_atual = "fundo"
    def trocar_musica(nome):
        nonlocal musica_atual

        if musica_atual != nome:
            pygame.mixer.music.stop()
            pygame.mixer.music.load(f"assets/sons/{nome}.mp3")
            pygame.mixer.music.set_volume(0.6)
            pygame.mixer.music.play(-1)
            musica_atual = nome

    # Loop principal
    while rodando:
        eventos = pygame.event.get()

        # Verificar saída do jogo
        for evento in eventos:
            if evento.type == pygame.QUIT:
                rodando = False

        # Capturar teclas pressionadas
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_ESCAPE]:
            rodando = False
        tela.fill((30, 30, 30))

        # a lógica do jogo fica pausada enquanto a tela está sendo coberta
        if not transicao.bloqueando():

            # TELA INICIAL
            if estado_jogo == "inicio":
                acao = tela_inicial.atualizar(tela, eventos)

                if acao == "iniciar":
                    audio.clique.play()
                    tela_personagem = TelaPersonagem()
                    estado_jogo = "personagem"
                elif acao == "sair":
                    rodando = False

            # ESCOLHA DO PERSONAGEM
            elif estado_jogo == "personagem":
                acao = tela_personagem.atualizar(tela, eventos)

                if acao == "jogar":
                    audio.clique.play()
                    skin = tela_personagem.skin_escolhida()

                    def comecar_fase1():
                        nonlocal estado_jogo
                        jogador.definir_skin(skin)
                        fase_atual.reiniciar()   # zera o timer de "entrada"
                        estado_jogo = "jogando"

                    transicao.iniciar("pokemon", comecar_fase1)
                elif acao == "voltar":
                    estado_jogo = "inicio"

            # EXECUÇÃO DA FASE
            elif estado_jogo == "jogando":
                venceu = fase_atual.iniciar(tela, teclas, jogador, eventos)
                # Alterna a trilha conforme o estado da fase
                if fase_atual.estado in ("desafio", "derrota", "reiniciando"):
                    trocar_musica("fundo_desafio")
                elif fase_atual.estado != "morte":
                    trocar_musica("fundo")

                if venceu:
                    if fase_atual.numero_fase == 3:
                        # passou pela última fase: tela de vitória
                        estado_jogo = "fim"

                        # para a música de fundo e toca a de vitória
                        pygame.mixer.music.fadeout(300)
                        audio.vitoria.play()
                        voltar_musica = True

                        tela_final = TelaFinal(
                            "vitoria",
                            "Você passou pelas 3 fases!",
                            estatisticas
                        )
                    else:
                        audio.porta.play()

                        # guardando as vidas antes de trocar de fase
                        vidas_restantes = fase_atual.vidas

                        def proxima_fase():
                            nonlocal fase_atual
                            if fase_atual.numero_fase == 1:
                                fase_atual = fase2
                            else:
                                fase_atual = fase3

                            # a próxima fase começa com as vidas que sobraram
                            fase_atual.reiniciar(vidas_restantes)

                            jogador.x = X_JOGADOR
                            jogador.y = Y_JOGADOR

                        transicao.iniciar("pokemon", proxima_fase)

                elif fase_atual.estado == "morte":
                    # sem vidas e sem reinícios: tela de derrota
                    estado_jogo = "fim"
                    pygame.mixer.music.fadeout(300)
                    audio.derrota.play()
                    voltar_musica = True
                    tela_final = TelaFinal(
                        "derrota",
                        f"Você não passou da fase {fase_atual.numero_fase} - sala {fase_atual.nome_sala}",
                        estatisticas
                    )

            # TELA FINAL (vitória ou derrota)
            else:
                # quando acabar, a música de fundo volta aos poucos
                if voltar_musica and not pygame.mixer.get_busy():
                    pygame.mixer.music.load("assets/sons/fundo.mp3")
                    pygame.mixer.music.set_volume(0.3)
                    pygame.mixer.music.play(-1, fade_ms=2000)
                    musica_atual = "fundo"
                    voltar_musica = False

                acao = tela_final.atualizar(tela, eventos)

                if acao in ("reiniciar", "menu"):
                    # se a musica de vitoria ainda estiver tocando, corta e volta a música
                    if voltar_musica:
                        audio.vitoria.stop()
                        audio.derrota.stop()
                        pygame.mixer.music.load("assets/sons/fundo.mp3")
                        pygame.mixer.music.set_volume(0.3)
                        pygame.mixer.music.play(-1)
                        musica_atual = "fundo"
                        voltar_musica = False
                    # começa tudo do zero, com a transição inicial (íris)
                    def recomecar_jogo():
                        nonlocal fase1, fase2, fase3, fase_atual, estado_jogo
                        for chave in estatisticas:
                            estatisticas[chave] = 0

                        fase1 = Fase(1, estatisticas, audio, transicao)
                        fase2 = Fase(2, estatisticas, audio, transicao)
                        fase3 = Fase(3, estatisticas, audio, transicao)
                        fase_atual = fase1
                        jogador.x = X_JOGADOR
                        jogador.y = Y_JOGADOR
                        if acao == "menu":
                            estado_jogo = "inicio"
                        else:
                            estado_jogo = "jogando"

                    transicao.iniciar("pokemon", recomecar_jogo)

                elif acao == "sair":
                    rodando = False

        # desenha a transição por cima de tudo
        transicao.atualizar(tela)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()