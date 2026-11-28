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
    """Fase 2: Painel estilo juiz/editor 16-bit em Pygame."""

    def desenhar(self, tela, eventos=None, teclas=None):
        tela.fill((226, 232, 240))

        # Barra lateral esquerda
        rail = pygame.Rect(0, 0, 56, self.altura)
        pygame.draw.rect(tela, (255, 255, 255), rail)
        pygame.draw.rect(tela, (30, 41, 59), rail, 2)

        logo = pygame.Rect(10, 14, 36, 36)
        pygame.draw.rect(tela, (21, 37, 63), logo)
        self._texto(tela, "D", self.fonte_titulo, (255, 255, 255), logo.center, centralizar=True)

        # Coluna esquerda (enunciado)
        col_esq = pygame.Rect(68, 14, 420, self.altura - 28)
        self._caixa_16bit(tela, col_esq, (255, 255, 255), (30, 41, 59), (96, 165, 250))

        self._texto(tela, "26.2P3Q1 - FUGA DO CIN", self.fonte_sub, (15, 23, 42), (col_esq.x + 16, col_esq.y + 14))
        badge = pygame.Rect(col_esq.right - 76, col_esq.y + 12, 60, 24)
        pygame.draw.rect(tela, (46, 158, 91), badge)
        self._texto(tela, "EASY", self.fonte_pequena, (255, 255, 255), badge.center, centralizar=True)

        self._texto(tela, "Time limit: 2000ms | Author: cinbora", self.fonte_pequena, (100, 116, 139), (col_esq.x + 16, col_esq.y + 44))
        self._texto(tela, "Colete os itens validos para escapar", self.fonte_corpo, (15, 23, 42), (col_esq.x + 16, col_esq.y + 76))
        self._texto(tela, "antes que as vidas acabem.", self.fonte_corpo, (15, 23, 42), (col_esq.x + 16, col_esq.y + 98))

        # Coluna direita (editor + console)
        dir_x = col_esq.right + 12
        dir_w = self.largura - dir_x - 14
        editor = pygame.Rect(dir_x, 14, dir_w, self.altura - 190)
        self._caixa_16bit(tela, editor, (255, 255, 255), (30, 41, 59), (96, 165, 250))

        gutter = pygame.Rect(editor.x + 6, editor.y + 6, 36, editor.height - 12)
        pygame.draw.rect(tela, (234, 179, 8), gutter)
        self._texto(tela, "1", self.fonte_pequena, (15, 23, 42), (gutter.centerx, gutter.y + 14), centralizar=True)
        self._texto(tela, "// Desafio ativo no CIn...", self.fonte_corpo, (29, 78, 216), (gutter.right + 12, gutter.y + 8))

        console = pygame.Rect(dir_x, editor.bottom + 10, dir_w, self.altura - editor.bottom - 24)
        self._caixa_16bit(tela, console, (241, 245, 249), (30, 41, 59), (96, 165, 250))
        self._texto(tela, "RUN CONSOLE", self.fonte_pequena, (15, 23, 42), (console.x + 14, console.y + 10))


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