import pygame

class BaseDesafioPygame:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
        self.fonte_titulo = pygame.font.SysFont("Courier New", 20, bold=True)
        self.fonte_sub = pygame.font.SysFont("Courier New", 15, bold=True)
        self.fonte_corpo = pygame.font.SysFont("Courier New", 14)
        self.fonte_pequena = pygame.font.SysFont("Courier New", 12, bold=True)
        self.fundo = None

    def _caixa_16bit(self, tela, rect, fundo, borda_externa, borda_interna):
        pygame.draw.rect(tela, fundo, rect, border_radius=4)
        pygame.draw.rect(tela, borda_interna, rect.inflate(-6, -6), width=2, border_radius=3)
        pygame.draw.rect(tela, borda_externa, rect, width=3, border_radius=4)

    def _texto(self, tela, texto, fonte, cor, pos, centralizar=False):
        surf = fonte.render(texto, True, cor)
        if centralizar:
            tela.blit(surf, surf.get_rect(center=pos))
        else:
            tela.blit(surf, pos)

    # desenha uma setinha para baixo (usada nos menus e caixas de seleção)
    def _seta_baixo(self, tela, x, y, cor):
        pygame.draw.polygon(tela, cor, [(x, y), (x + 8, y), (x + 4, y + 5)])

    # desenha uma linha de código com cores (palavras-chave, textos, números e comentários)
    def _linha_codigo(self, tela, linha, x, y, chaves, cores, comentario):
        fonte = self.fonte_corpo
        largura_letra = fonte.size("M")[0]

        # linha inteira de comentário
        if linha.strip().startswith(comentario):
            self._texto(tela, linha, fonte, cores["comentario"], (x, y))
            return

        i = 0
        while i < len(linha):
            letra = linha[i]

            # texto entre aspas
            if letra == '"':
                fim = linha.find('"', i + 1)
                if fim == -1:
                    fim = len(linha) - 1
                trecho = linha[i:fim + 1]
                cor = cores["texto"]

            # palavra (letras, números, _ e $)
            elif letra.isalnum() or letra in "_$":
                fim = i
                while fim + 1 < len(linha) and (linha[fim + 1].isalnum() or linha[fim + 1] in "_$"):
                    fim += 1
                trecho = linha[i:fim + 1]
                if trecho in chaves:
                    cor = cores["chave"]
                elif trecho.isdigit():
                    cor = cores["numero"]
                else:
                    cor = cores["padrao"]

            # símbolo solto ( ) ; = etc.
            else:
                fim = i
                trecho = letra
                cor = cores["padrao"]

            if trecho != " ":
                self._texto(tela, trecho, fonte, cor, (x + i * largura_letra, y))
            i = fim + 1

    # desenha um editor de código com números de linha
    def _editor(self, tela, rect, linhas, chaves, cores, comentario, cor_margem, cor_numero):
        margem = pygame.Rect(rect.x, rect.y, 36, rect.height)
        pygame.draw.rect(tela, cor_margem, margem)
        for i in range(len(linhas)):
            y = rect.y + 8 + i * 18
            if y + 18 > rect.bottom:
                return
            numero = self.fonte_pequena.render(str(i + 1), True, cor_numero)
            tela.blit(numero, numero.get_rect(topright=(margem.right - 6, y + 2)))
            self._linha_codigo(tela, linhas[i], margem.right + 8, y, chaves, cores, comentario)

    def desenhar(self, tela, eventos=None, teclas=None):
        raise NotImplementedError

class CadernoPygame(BaseDesafioPygame):
    """Fase 1: Caderno 16-bit em Pygame."""

    def desenhar(self, tela, eventos=None, teclas=None):
        # Mesa de madeira
        tela.fill((158, 115, 74))
        for y in range(0, self.altura, 48):
            pygame.draw.line(tela, (140, 98, 59), (0, y), (self.largura, y), 2)

        # Caderno centralizado
        cad_w = min(1040, self.largura - 80)
        cad_h = min(620, self.altura - 50)
        cad_x = (self.largura - cad_w) // 2
        cad_y = (self.altura - cad_h) // 2

        # Sombra e capa
        pygame.draw.rect(tela, (92, 65, 40), (cad_x + 6, cad_y + 8, cad_w, cad_h))
        pygame.draw.rect(tela, (74, 88, 110), (cad_x, cad_y, cad_w, cad_h))
        pygame.draw.rect(tela, (44, 53, 69), (cad_x, cad_y, cad_w, cad_h), 4)

        meio_x = cad_x + cad_w // 2
        margem = 18
        pag_w = (cad_w // 2) - margem - 16
        pag_h = cad_h - margem * 2

        esq = pygame.Rect(cad_x + margem, cad_y + margem, pag_w, pag_h)
        dir_ = pygame.Rect(meio_x + 16, cad_y + margem, pag_w, pag_h)

        for pag in (esq, dir_):
            pygame.draw.rect(tela, (243, 239, 228), pag)
            pygame.draw.rect(tela, (44, 53, 69), pag, 2)
            for y in range(pag.y + 34, pag.bottom - 12, 24):
                pygame.draw.line(tela, (223, 217, 202), (pag.x + 12, y), (pag.right - 12, y), 1)

        # Lombada e espiral
        pygame.draw.rect(tela, (44, 53, 69), (meio_x - 16, cad_y + 6, 32, cad_h - 12))
        for y in range(cad_y + 24, cad_y + cad_h - 20, 32):
            pygame.draw.rect(tela, (163, 172, 189), (meio_x - 24, y, 48, 5))
            pygame.draw.rect(tela, (82, 88, 102), (meio_x - 24, y + 6, 48, 5))

        # Conteúdo da página esquerda
        cor_grafite = (63, 61, 57)
        self._texto(tela, "ARITMETICA MODULAR", self.fonte_sub, cor_grafite, (esq.centerx, esq.y + 18), centralizar=True)
        pygame.draw.line(tela, (107, 103, 95), (esq.x + 30, esq.y + 30), (esq.right - 30, esq.y + 30), 2)

        formulas = [
            "a == b (mod m)  <=>  m | (a - b)",
            "a * x == 1 (mod m)   [Inverso]",
            "mdc(a, m) = 1",
            "(a + c) == (b + d) (mod m)",
            "(a * c) == (b * d) (mod m)",
            "a^(p-1) == 1 (mod p)  [Fermat]",
        ]
        for idx, linha in enumerate(formulas):
            self._texto(tela, linha, self.fonte_corpo, cor_grafite, (esq.x + 24, esq.y + 48 + idx * 26))

        # Conteúdo da página direita
        self._texto(tela, "DESAFIO EM ANDAMENTO", self.fonte_sub, cor_grafite, (dir_.centerx, dir_.y + 18), centralizar=True)
        pygame.draw.line(tela, (107, 103, 95), (dir_.x + 30, dir_.y + 30), (dir_.right - 30, dir_.y + 30), 2)
        self._texto(tela, "Colete as palavras permitidas", self.fonte_corpo, cor_grafite, (dir_.x + 24, dir_.y + 52))
        self._texto(tela, "e evite as palavras proibidas!", self.fonte_corpo, cor_grafite, (dir_.x + 24, dir_.y + 76))


class DikastisPygame(BaseDesafioPygame):
    """Fase 2: site de juiz online (estilo Dikastis) em Pygame."""

    CODIGO = [
        "# Fuga do Grad 5 - sem break!",
        "meta = int(input())",
        'proibidas = ["BREAK", "NONE", "SETS"]',
        "coletadas = 0",
        "vidas = 3",
        "fim = False",
        "",
        "while not fim:",
        "    palavra = input().upper()",
        "    if palavra in proibidas:",
        "        vidas -= 1",
        "    else:",
        "        coletadas += 1",
        "    if vidas == 0 or coletadas == meta:",
        "        fim = True",
        "",
        'print(f"Coletadas: {coletadas}")',
        'print(f"Vidas: {vidas}")',
    ]
    CHAVES = ["def", "while", "if", "else", "elif", "not", "in", "or", "and",
              "True", "False", "print", "input", "int", "for", "return", "f"]
    CORES = {
        "padrao": (30, 41, 59),
        "chave": (124, 58, 237),
        "texto": (22, 128, 61),
        "numero": (194, 65, 12),
        "comentario": (148, 163, 184),
    }
    ENTRADA = ["5", "while", "print", "BREAK", "def", "list"]
    SAIDA = ["Coletadas: 5", "Vidas: 2"]

    AZUL_ESCURO = (21, 37, 63)
    CINZA_TEXTO = (71, 85, 105)

    def desenhar(self, tela, eventos=None, teclas=None):
        # a parte parada da tela é desenhada uma vez só e guardada
        if self.fundo is None:
            self.fundo = pygame.Surface((self.largura, self.altura))
            self.desenhar_fundo(self.fundo)
        tela.blit(self.fundo, (0, 0))

        tempo = pygame.time.get_ticks()

        # cursor piscando no fim do código
        if (tempo // 500) % 2 == 0:
            ultima = self.CODIGO[-1]
            x = self.editor.x + 44 + len(ultima) * self.fonte_corpo.size("M")[0] + 2
            y = self.editor.y + 8 + (len(self.CODIGO) - 1) * 18
            pygame.draw.rect(tela, self.AZUL_ESCURO, (x, y, 2, 16))

        # saída do console aparecendo aos poucos, em loop
        etapa = (tempo // 900) % (len(self.SAIDA) + 4)
        for i in range(min(etapa, len(self.SAIDA))):
            self._texto(tela, self.SAIDA[i], self.fonte_corpo, self.AZUL_ESCURO,
                        (self.coluna_saida + 12, self.console.y + 40 + i * 20))
        if etapa > len(self.SAIDA):
            selo = pygame.Rect(self.coluna_saida + 12, self.console.y + 40 + len(self.SAIDA) * 20 + 8, 120, 24)
            pygame.draw.rect(tela, (34, 160, 90), selo, border_radius=6)
            self._texto(tela, "ACCEPTED", self.fonte_pequena, (255, 255, 255), selo.center, centralizar=True)

    def desenhar_fundo(self, tela):
        topo = 50  # a barra de palavras e corações fica em cima
        tela.fill((241, 244, 248))

        # ---------- barra lateral com logo e ícones ----------
        lateral = pygame.Rect(0, topo, 64, self.altura - topo)
        pygame.draw.rect(tela, (255, 255, 255), lateral)
        pygame.draw.line(tela, (226, 232, 240), (lateral.right, topo), (lateral.right, self.altura), 2)
        self._texto(tela, "D", self.fonte_titulo, self.AZUL_ESCURO, (32, topo + 36), centralizar=True)
        pygame.draw.line(tela, self.AZUL_ESCURO, (22, topo + 50), (42, topo + 50), 3)

        cinza = (120, 130, 145)
        # casinha
        pygame.draw.polygon(tela, cinza, [(20, topo + 128), (32, topo + 116), (44, topo + 128)], 2)
        pygame.draw.rect(tela, cinza, (24, topo + 128, 16, 12), 2)
        # lista (selecionada)
        pygame.draw.rect(tela, (234, 179, 8), (0, topo + 172, 5, 44), border_radius=2)
        for i in range(3):
            pygame.draw.rect(tela, (234, 179, 8), (20, topo + 182 + i * 9, 5, 5))
            pygame.draw.line(tela, cinza, (29, topo + 184 + i * 9), (44, topo + 184 + i * 9), 2)
        # pessoas
        pygame.draw.circle(tela, cinza, (27, topo + 262), 5, 2)
        pygame.draw.circle(tela, cinza, (39, topo + 262), 5, 2)
        pygame.draw.rect(tela, cinza, (19, topo + 270, 28, 8), 2, border_radius=4)
        # sair
        pygame.draw.rect(tela, cinza, (21, topo + 330, 14, 20), 2)
        pygame.draw.line(tela, cinza, (30, topo + 340), (45, topo + 340), 2)
        pygame.draw.polygon(tela, cinza, [(45, topo + 335), (50, topo + 340), (45, topo + 345)])

        # ---------- cabeçalho ----------
        self._texto(tela, "Problems/", self.fonte_titulo, self.AZUL_ESCURO, (84, topo + 16))
        self._texto(tela, "Problem", self.fonte_sub, self.AZUL_ESCURO, (360, topo + 18))
        pygame.draw.rect(tela, self.AZUL_ESCURO, (348, topo + 42, 96, 4), border_radius=2)
        self._texto(tela, "Submissions", self.fonte_sub, self.CINZA_TEXTO, (476, topo + 18))
        self._texto(tela, "Oi, Estudante!", self.fonte_sub, self.AZUL_ESCURO, (722, topo + 18))
        pygame.draw.circle(tela, (234, 140, 60), (912, topo + 26), 18)
        self._texto(tela, "E", self.fonte_sub, (255, 255, 255), (912, topo + 26), centralizar=True)
        pygame.draw.line(tela, (226, 232, 240), (64, topo + 56), (self.largura, topo + 56), 2)

        # ---------- título do problema ----------
        self._texto(tela, "26.2L2Q4 - Fuga do Grad 5", self.fonte_sub, self.AZUL_ESCURO, (84, topo + 74))
        selo = pygame.Rect(360, topo + 70, 62, 24)
        pygame.draw.rect(tela, (220, 38, 38), selo, border_radius=6)
        self._texto(tela, "HARD", self.fonte_pequena, (255, 255, 255), selo.center, centralizar=True)

        # ---------- card do enunciado (esquerda) ----------
        card = pygame.Rect(80, topo + 106, 360, self.altura - topo - 118)
        pygame.draw.rect(tela, (255, 255, 255), card, border_radius=10)
        pygame.draw.rect(tela, (226, 232, 240), card, 2, border_radius=10)

        x = card.x + 16
        y = card.y + 14
        self._texto(tela, "Time limit: 1000ms", self.fonte_pequena, self.CINZA_TEXTO, (x, y))
        self._texto(tela, "Author: monitoria_ip", self.fonte_pequena, self.CINZA_TEXTO, (x, y + 18))
        self._texto(tela, "Valid: true", self.fonte_pequena, self.CINZA_TEXTO, (x, y + 36))
        botao = pygame.Rect(card.right - 92, y, 76, 30)
        pygame.draw.rect(tela, self.AZUL_ESCURO, botao, border_radius=6)
        self._texto(tela, "Solve", self.fonte_sub, (255, 255, 255), botao.center, centralizar=True)

        self._texto(tela, "Problem Statement", self.fonte_sub, self.AZUL_ESCURO, (x, y + 70))
        enunciado = [
            "Tablito ficou preso no Grad 5",
            "e só sai com a aprovação do",
            "professor! Para isso, precisa",
            "coletar os comandos permitidos",
            "e fugir dos proibidos.",
        ]
        for i in range(len(enunciado)):
            self._texto(tela, enunciado[i], self.fonte_corpo, self.CINZA_TEXTO, (x, y + 98 + i * 19))

        self._texto(tela, "Entrada", self.fonte_sub, self.AZUL_ESCURO, (x, y + 202))
        entrada = [
            "Um inteiro N (a meta) e depois",
            "uma palavra por linha.",
        ]
        for i in range(len(entrada)):
            self._texto(tela, entrada[i], self.fonte_corpo, self.CINZA_TEXTO, (x, y + 228 + i * 19))

        self._texto(tela, "Saída", self.fonte_sub, self.AZUL_ESCURO, (x, y + 280))
        saida = [
            "Quantas palavras foram",
            "coletadas e as vidas restantes.",
        ]
        for i in range(len(saida)):
            self._texto(tela, saida[i], self.fonte_corpo, self.CINZA_TEXTO, (x, y + 306 + i * 19))

        aviso = pygame.Rect(x, y + 358, card.width - 32, 74)
        pygame.draw.rect(tela, (254, 243, 199), aviso, border_radius=6)
        pygame.draw.rect(tela, (234, 179, 8), (aviso.x, aviso.y, 5, aviso.height))
        self._texto(tela, "Atenção!", self.fonte_sub, (146, 64, 14), (aviso.x + 14, aviso.y + 8))
        self._texto(tela, "Proibido usar break, None,", self.fonte_corpo, (146, 64, 14), (aviso.x + 14, aviso.y + 32))
        self._texto(tela, "global e recursão.", self.fonte_corpo, (146, 64, 14), (aviso.x + 14, aviso.y + 50))

        # ---------- linguagem e botões (direita) ----------
        dir_x = card.right + 16
        dir_w = self.largura - dir_x - 14
        linguagem = pygame.Rect(dir_x, topo + 68, 150, 30)
        pygame.draw.rect(tela, (255, 255, 255), linguagem, border_radius=6)
        pygame.draw.rect(tela, (203, 213, 225), linguagem, 2, border_radius=6)
        self._texto(tela, "Python 3", self.fonte_sub, self.AZUL_ESCURO, (linguagem.x + 10, linguagem.y + 7))
        self._seta_baixo(tela, linguagem.right - 20, linguagem.y + 13, self.AZUL_ESCURO)

        submit = pygame.Rect(self.largura - 14 - 96, topo + 68, 96, 30)
        run = pygame.Rect(submit.x - 84, topo + 68, 74, 30)
        pygame.draw.rect(tela, (255, 255, 255), run, border_radius=6)
        pygame.draw.rect(tela, self.AZUL_ESCURO, run, 2, border_radius=6)
        self._texto(tela, "Run", self.fonte_sub, self.AZUL_ESCURO, run.center, centralizar=True)
        pygame.draw.rect(tela, self.AZUL_ESCURO, submit, border_radius=6)
        self._texto(tela, "Submit", self.fonte_sub, (255, 255, 255), submit.center, centralizar=True)

        # ---------- editor de código ----------
        self.editor = pygame.Rect(dir_x, topo + 106, dir_w, 348)
        pygame.draw.rect(tela, (255, 255, 255), self.editor)
        pygame.draw.rect(tela, (253, 246, 219), (self.editor.x, self.editor.y + 6, self.editor.width, 18))
        self._editor(tela, self.editor, self.CODIGO, self.CHAVES, self.CORES, "#",
                     (234, 196, 96), (120, 90, 20))
        pygame.draw.rect(tela, (226, 232, 240), self.editor, 2)

        # ---------- console ----------
        self._texto(tela, "Run Console", self.fonte_sub, self.AZUL_ESCURO, (dir_x, self.editor.bottom + 10))
        self.console = pygame.Rect(dir_x, self.editor.bottom + 34, dir_w, self.altura - self.editor.bottom - 46)
        pygame.draw.rect(tela, (255, 255, 255), self.console, border_radius=10)
        pygame.draw.rect(tela, (226, 232, 240), self.console, 2, border_radius=10)

        self.coluna_saida = self.console.x + self.console.width // 2
        pygame.draw.line(tela, (234, 196, 96), (self.coluna_saida, self.console.y + 12),
                         (self.coluna_saida, self.console.bottom - 12), 2)
        self._texto(tela, "Input", self.fonte_sub, self.AZUL_ESCURO, (self.console.x + 14, self.console.y + 12))
        self._texto(tela, "Output", self.fonte_sub, self.AZUL_ESCURO, (self.coluna_saida + 12, self.console.y + 12))
        for i in range(len(self.ENTRADA)):
            y = self.console.y + 40 + i * 18
            if y + 18 < self.console.bottom:
                self._texto(tela, self.ENTRADA[i], self.fonte_corpo, self.CINZA_TEXTO, (self.console.x + 14, y))


class EdaPlaygroundPygame(BaseDesafioPygame):
    """Fase 1: simulador de Verilog (estilo EDA Playground) em Pygame."""

    TESTBENCH = [
        "// Testbench: testa as portas",
        "module tb;",
        "  reg a, b;",
        "  wire y_and, y_xor;",
        "  porta_and u1 (a, b, y_and);",
        "  porta_xor u2 (a, b, y_xor);",
        "",
        "  initial begin",
        '    $dumpfile("dump.vcd");',
        "    $dumpvars(0, tb);",
        "    a = 0; b = 0; #10;",
        "    a = 0; b = 1; #10;",
        "    a = 1; b = 0; #10;",
        "    a = 1; b = 1; #10;",
        "    $finish;",
        "  end",
        "endmodule",
    ]
    DESIGN = [
        "// Design: portas logicas",
        "module porta_and (",
        "  input  a, b,",
        "  output y",
        ");",
        "  assign y = a & b;",
        "endmodule",
        "",
        "module porta_xor (",
        "  input  a, b,",
        "  output y",
        ");",
        "  assign y = a ^ b;",
        "endmodule",
    ]
    CHAVES = ["module", "endmodule", "input", "output", "reg", "wire", "assign",
              "initial", "begin", "end", "always", "if", "else",
              "$dumpfile", "$dumpvars", "$display", "$finish"]
    CORES = {
        "padrao": (40, 40, 40),
        "chave": (119, 0, 136),
        "texto": (170, 17, 17),
        "numero": (17, 102, 68),
        "comentario": (170, 85, 0),
    }
    LOG = [
        "> iverilog -Wall design.sv testbench.sv",
        "> vvp a.out",
        "VCD info: dumpfile dump.vcd opened",
        "t=0   a=0 b=0  and=0 xor=0",
        "t=10  a=0 b=1  and=0 xor=1",
        "t=20  a=1 b=0  and=0 xor=1",
        "t=30  a=1 b=1  and=1 xor=0",
        "testbench.sv:16: $finish called",
        "Done",
    ]
    # valores dos sinais em cada instante (repetem em loop na onda)
    SINAIS = [
        ("a", [0, 0, 1, 1]),
        ("b", [0, 1, 0, 1]),
        ("and", [0, 0, 0, 1]),
        ("xor", [0, 1, 1, 0]),
    ]

    AZUL = (26, 86, 157)
    AZUL_CLARO = (66, 133, 204)

    def desenhar(self, tela, eventos=None, teclas=None):
        # a parte parada da tela é desenhada uma vez só e guardada
        if self.fundo is None:
            self.fundo = pygame.Surface((self.largura, self.altura))
            self.desenhar_fundo(self.fundo)
        tela.blit(self.fundo, (0, 0))

        tempo = pygame.time.get_ticks()

        # log da simulação aparecendo linha por linha, em loop
        quantas = (tempo // 700) % (len(self.LOG) + 4)
        for i in range(min(quantas, len(self.LOG))):
            if self.LOG[i] == "Done":
                cor = (22, 128, 61)
            else:
                cor = (40, 40, 40)
            self._texto(tela, self.LOG[i], self.fonte_pequena, cor, (self.log.x + 12, self.log.y + 40 + i * 17))

        # ondas do EPWave andando para a esquerda
        self.desenhar_ondas(tela, tempo)

    def desenhar_ondas(self, tela, tempo):
        area = self.onda
        inicio_x = area.x + 52
        largura_passo = 46
        deslocamento = (tempo // 25) % (largura_passo * 4)

        for s in range(len(self.SINAIS)):
            nome, valores = self.SINAIS[s]
            base = area.y + 52 + s * 40
            alto = base - 18
            self._texto(tela, nome, self.fonte_pequena, (200, 200, 200), (area.x + 10, base - 14))

            y_anterior = 0
            passo = 0
            x = inicio_x - deslocamento
            while x < area.right - 8:
                valor = valores[passo % 4]
                if valor == 1:
                    y = alto
                else:
                    y = base
                x_fim = min(x + largura_passo, area.right - 8)
                x_ini = max(x, inicio_x)
                if x_fim > x_ini:
                    if x_ini == x and passo > 0 and y != y_anterior:
                        pygame.draw.line(tela, (0, 220, 90), (x_ini, alto), (x_ini, base), 2)
                    pygame.draw.line(tela, (0, 220, 90), (x_ini, y), (x_fim, y), 2)
                y_anterior = y
                passo += 1
                x += largura_passo

    def desenhar_fundo(self, tela):
        topo = 50  # a barra de palavras e corações fica em cima
        tela.fill((232, 236, 241))

        # ---------- barra azul do site ----------
        barra = pygame.Rect(0, topo, self.largura, 50)
        pygame.draw.rect(tela, self.AZUL, barra)
        # logo: nuvem branca com "EDA"
        pygame.draw.circle(tela, (255, 255, 255), (30, topo + 30), 14)
        pygame.draw.circle(tela, (255, 255, 255), (48, topo + 22), 16)
        pygame.draw.circle(tela, (255, 255, 255), (64, topo + 30), 12)
        pygame.draw.rect(tela, (255, 255, 255), (28, topo + 30, 40, 14))
        self._texto(tela, "EDA", self.fonte_pequena, self.AZUL, (47, topo + 35), centralizar=True)
        self._texto(tela, "playground", self.fonte_titulo, (255, 255, 255), (84, topo + 14))

        x = 236
        for nome in ["New", "Run", "Save"]:
            botao = pygame.Rect(x, topo + 8, 64, 34)
            pygame.draw.rect(tela, self.AZUL_CLARO, botao, border_radius=4)
            self._texto(tela, nome, self.fonte_sub, (255, 255, 255), botao.center, centralizar=True)
            x += 70

        x = 560
        for nome in ["Resources", "Help", "Profile"]:
            self._texto(tela, nome, self.fonte_sub, (255, 255, 255), (x, topo + 17))
            largura_nome = self.fonte_sub.size(nome)[0]
            self._seta_baixo(tela, x + largura_nome + 6, topo + 24, (255, 255, 255))
            x += largura_nome + 40

        # ---------- barra lateral ----------
        lateral = pygame.Rect(8, topo + 58, 206, self.altura - topo - 66)
        pygame.draw.rect(tela, (255, 255, 255), lateral)
        pygame.draw.rect(tela, (200, 208, 218), lateral, 2)
        x = lateral.x + 12
        y = lateral.y + 12

        self._texto(tela, "Languages & Libs", self.fonte_sub, self.AZUL, (x, y))
        self._texto(tela, "Testbench + Design", self.fonte_pequena, (60, 60, 60), (x, y + 26))
        caixa = pygame.Rect(x, y + 46, lateral.width - 24, 24)
        pygame.draw.rect(tela, (200, 208, 218), caixa, 1)
        self._texto(tela, "SystemVerilog", self.fonte_pequena, (40, 40, 40), (caixa.x + 6, caixa.y + 5))
        self._seta_baixo(tela, caixa.right - 14, caixa.y + 10, (40, 40, 40))

        y += 92
        self._texto(tela, "Tools & Simulators", self.fonte_sub, self.AZUL, (x, y))
        caixa = pygame.Rect(x, y + 26, lateral.width - 24, 24)
        pygame.draw.rect(tela, (200, 208, 218), caixa, 1)
        self._texto(tela, "Icarus Verilog", self.fonte_pequena, (40, 40, 40), (caixa.x + 6, caixa.y + 5))
        self._seta_baixo(tela, caixa.right - 14, caixa.y + 10, (40, 40, 40))
        self._texto(tela, "Compile options", self.fonte_pequena, (60, 60, 60), (x, y + 60))
        caixa = pygame.Rect(x, y + 78, lateral.width - 24, 24)
        pygame.draw.rect(tela, (200, 208, 218), caixa, 1)
        self._texto(tela, "-Wall -g2012", self.fonte_pequena, (40, 40, 40), (caixa.x + 6, caixa.y + 5))
        marcado = pygame.Rect(x, y + 114, 14, 14)
        pygame.draw.rect(tela, self.AZUL, marcado)
        pygame.draw.line(tela, (255, 255, 255), (marcado.x + 3, marcado.y + 7), (marcado.x + 6, marcado.y + 10), 2)
        pygame.draw.line(tela, (255, 255, 255), (marcado.x + 6, marcado.y + 10), (marcado.x + 11, marcado.y + 3), 2)
        self._texto(tela, "Open EPWave", self.fonte_pequena, (60, 60, 60), (x + 22, y + 115))

        y += 152
        self._texto(tela, "Examples", self.fonte_sub, self.AZUL, (x, y))
        exemplos = ["Portas Logicas", "Meio Somador", "Somador Completo", "Multiplexador",
                    "Decodificador", "Flip-Flop D", "Contador 4 bits", "Maquina de Estados"]
        for i in range(len(exemplos)):
            self._texto(tela, exemplos[i], self.fonte_corpo, self.AZUL_CLARO, (x + 6, y + 28 + i * 22))

        # ---------- editores testbench.sv e design.sv ----------
        area_x = lateral.right + 8
        area_w = self.largura - area_x - 8
        metade = (area_w - 8) // 2
        for i in range(2):
            caixa = pygame.Rect(area_x + i * (metade + 8), topo + 58, metade, 372)
            pygame.draw.rect(tela, (244, 246, 249), caixa)
            pygame.draw.rect(tela, (200, 208, 218), caixa, 2)
            if i == 0:
                nome = "testbench.sv"
                linhas = self.TESTBENCH
            else:
                nome = "design.sv"
                linhas = self.DESIGN
            aba = pygame.Rect(caixa.x + 6, caixa.y + 6, 120, 24)
            pygame.draw.rect(tela, self.AZUL_CLARO, aba, border_radius=3)
            self._texto(tela, nome, self.fonte_pequena, (255, 255, 255), aba.center, centralizar=True)
            mais = pygame.Rect(aba.right + 6, aba.y + 3, 18, 18)
            pygame.draw.rect(tela, self.AZUL_CLARO, mais, 2, border_radius=2)
            self._texto(tela, "+", self.fonte_sub, self.AZUL_CLARO, mais.center, centralizar=True)

            codigo = pygame.Rect(caixa.x + 6, caixa.y + 36, caixa.width - 12, caixa.height - 42)
            pygame.draw.rect(tela, (255, 255, 255), codigo)
            self._editor(tela, codigo, linhas, self.CHAVES, self.CORES, "//",
                         (238, 240, 243), (150, 150, 150))

        # ---------- log (esquerda) e EPWave (direita) ----------
        baixo_y = topo + 58 + 372 + 8
        baixo_h = self.altura - baixo_y - 8
        self.log = pygame.Rect(area_x, baixo_y, metade, baixo_h)
        pygame.draw.rect(tela, (255, 255, 255), self.log)
        pygame.draw.rect(tela, (200, 208, 218), self.log, 2)
        aba = pygame.Rect(self.log.x + 6, self.log.y + 6, 60, 24)
        pygame.draw.rect(tela, (244, 246, 249), aba)
        pygame.draw.rect(tela, (200, 208, 218), aba, 1)
        self._texto(tela, "Log", self.fonte_sub, (40, 40, 40), aba.center, centralizar=True)
        aba = pygame.Rect(aba.right + 4, aba.y, 72, 24)
        pygame.draw.rect(tela, self.AZUL_CLARO, aba)
        self._texto(tela, "Share", self.fonte_sub, (255, 255, 255), aba.center, centralizar=True)

        self.onda = pygame.Rect(self.log.right + 8, baixo_y, metade, baixo_h)
        pygame.draw.rect(tela, (16, 20, 26), self.onda)
        pygame.draw.rect(tela, (200, 208, 218), self.onda, 2)
        self._texto(tela, "EPWave - dump.vcd", self.fonte_pequena, (200, 200, 200), (self.onda.x + 10, self.onda.y + 10))
        for i in range(len(self.SINAIS)):
            y = self.onda.y + 58 + i * 40
            pygame.draw.line(tela, (40, 48, 58), (self.onda.x + 6, y), (self.onda.right - 6, y), 1)


def criar_desafio_por_fase(numero_fase, largura, altura):
    if numero_fase == 3:
        return CadernoPygame(largura, altura)
    if numero_fase == 2:
        return DikastisPygame(largura, altura)
    return EdaPlaygroundPygame(largura, altura)