import pygame

class BaseDesafioPygame:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
        self.fonte_titulo = pygame.font.SysFont("Courier New", 20, bold=True)
        self.fonte_sub = pygame.font.SysFont("Courier New", 15, bold=True)
        self.fonte_corpo = pygame.font.SysFont("Courier New", 14)
        self.fonte_pequena = pygame.font.SysFont("Courier New", 12, bold=True)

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
    """Fase 3: Painel estilo EDA Playground azul e branco em Pygame."""

    def desenhar(self, tela, eventos=None, teclas=None):
        tela.fill((216, 226, 238))

        # Barra superior
        top = pygame.Rect(0, 0, self.largura, 44)
        pygame.draw.rect(tela, (26, 86, 157), top)
        self._texto(tela, "EDA PLAYGROUND - DESAFIO FINAL", self.fonte_sub, (255, 255, 255), (16, 13))

        # Sidebar esquerda
        side = pygame.Rect(8, 52, 230, self.altura - 60)
        self._caixa_16bit(tela, side, (255, 255, 255), (30, 58, 95), (74, 144, 226))
        self._texto(tela, "TOOLS & SIMULATORS", self.fonte_pequena, (26, 86, 157), (side.x + 12, side.y + 14))
        self._texto(tela, "* Icarus Verilog 12.0", self.fonte_corpo, (30, 41, 59), (side.x + 12, side.y + 42))
        self._texto(tela, "* Verilator", self.fonte_corpo, (30, 41, 59), (side.x + 12, side.y + 66))

        # Dois editores lado a lado
        area_x = side.right + 8
        area_w = self.largura - area_x - 8
        metade_w = (area_w - 8) // 2
        ed_h = self.altura - 220

        tb = pygame.Rect(area_x, 52, metade_w, ed_h)
        design = pygame.Rect(tb.right + 8, 52, metade_w, ed_h)

        for box, titulo in ((tb, "testbench.sv"), (design, "design.sv")):
            self._caixa_16bit(tela, box, (255, 255, 255), (30, 58, 95), (74, 144, 226))
            pygame.draw.rect(tela, (235, 243, 250), (box.x + 6, box.y + 6, box.width - 12, 26))
            self._texto(tela, titulo, self.fonte_pequena, (26, 86, 157), (box.x + 14, box.y + 12))

        # Log inferior
        log = pygame.Rect(area_x, tb.bottom + 8, area_w, self.altura - tb.bottom - 16)
        self._caixa_16bit(tela, log, (255, 255, 255), (30, 58, 95), (74, 144, 226))
        self._texto(tela, "LOG / SIMULACAO ATIVA", self.fonte_pequena, (26, 86, 157), (log.x + 14, log.y + 12))


def criar_desafio_por_fase(numero_fase, largura, altura):
    if numero_fase == 3:
        return CadernoPygame(largura, altura)
    if numero_fase == 2:
        return DikastisPygame(largura, altura)
    return EdaPlaygroundPygame(largura, altura)