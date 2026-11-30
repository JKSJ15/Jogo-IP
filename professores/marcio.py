import pygame
import sys


class Treinador35Anos(pygame.sprite.Sprite):
    PALETTE = {
        ".": None,              # Transparente
        "K": (24, 24, 24),      # Contorno escuro
        "H": (88, 56, 36),      # Cabelo castanho cacheado
        "D": (52, 32, 20),      # Sombra/textura dos cachos
        "S": (248, 200, 152),   # Pele
        "J": (224, 172, 128),   # Sombra sutil do maxilar (rosto liso, sem barba)
        "T": (42, 42, 48),      # Camisa polo preta (ombros mais largos, sem mochila)
        "C": (82, 82, 92),      # Gola da camisa polo
        "P": (30, 30, 36),      # Calça preta comprida
        "B": (46, 46, 54),      # Dobra da calça preta
        "R": (200, 44, 44),     # Tênis vermelho
        "W": (248, 248, 248),   # Detalhe branco do tênis
    }

    # Desenho pixel a pixel (16x27): homem de 35 anos sem barba, ombros largos, cabelo cacheado e polo preta
    SPRITE_DATA = [
        "...KKKKKKKK.....",
        "..KHHHHHHHHK....",
        ".KHHDDDDDDHHK...",
        ".KHDHHHHHHHDHK..",
        ".KHHSSSSSSSHHK..",
        "..KHSSSSSSSHK...",
        "..KSSKSSKSSSK...",
        "..KSSSSSSSSSK...",
        "...KSJJJJJSK....",
        "....KKKKKKK.....",
        ".KKKTTCCCTTKKK..",
        "KTTTTTTCTTTTTTK.",
        "KTTTTTTTTTTTTTK.",
        "KSSTTTTTTTTTSSK.",
        "KSSTTTTTTTTTSSK.",
        "KKKTTTTTTTTTKKK.",
        "..KKPPPPPPPPKK..",
        "...KPPPPPPPPK...",
        "...KPPPBPPPPK...",
        "...KPPPKPPPPK...",
        "...KPPPKPPPPK...",
        "...KPPPKPPPPK...",
        "...KPPPKPPPPK...",
        "...KRRRKRRRRK...",
        "..KWWRRKRRRRWWK.",
        "..KKKKKKKKKKKKK.",
        "................",
    ]

    def __init__(self, x, y, scale=4, speed=3):
        super().__init__()
        w, h = 16, 27
        self.speed = speed

        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        for row_idx, row in enumerate(self.SPRITE_DATA):
            for col_idx, char in enumerate(row):
                color = self.PALETTE.get(char)
                if color:
                    surf.set_at((col_idx, row_idx), color)

        self.image_right = pygame.transform.scale(surf, (w * scale, h * scale))
        self.image_left = pygame.transform.flip(self.image_right, True, False)
        self.image = self.image_right
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, keys=None, screen_w=None, screen_h=None):
        if keys is None:
            keys = pygame.key.get_pressed()
        if screen_w is None or screen_h is None:
            surface = pygame.display.get_surface()
            if surface:
                screen_w, screen_h = surface.get_size()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
            self.image = self.image_left
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
            self.image = self.image_right
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed

        if screen_w and screen_h:
            self.rect.clamp_ip(pygame.Rect(0, 0, screen_w, screen_h))


def main():
    pygame.init()
    screen = pygame.display.set_mode((480, 320))
    pygame.display.set_caption("Personagem 35 Anos - Sem Barba")
    clock = pygame.time.Clock()

    jogador = Treinador35Anos(240, 160)
    grupo = pygame.sprite.Group(jogador)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        grupo.update()
        screen.fill((120, 200, 104))
        grupo.draw(screen)
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()