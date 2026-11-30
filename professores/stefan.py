import pygame
import sys


class Professor(pygame.sprite.Sprite):
    PALETTE = {
        ".": None,              # Transparente
        "K": (24, 24, 24),      # Contorno escuro
        "W": (242, 244, 248),   # Cabelo branco nas laterais
        "H": (188, 194, 204),   # Sombra do cabelo branco
        "S": (248, 200, 152),   # Pele (topo calvo, rosto e braços)
        "J": (224, 172, 128),   # Sombra sutil do rosto
        "G": (144, 150, 160),   # Listra vertical cinza da camisa
        "C": (248, 248, 252),   # Listra vertical branca da camisa
        "B": (88, 92, 100),     # Linha central dos botões
        "P": (44, 48, 56),      # Calça social escura
        "D": (62, 68, 78),      # Dobra da calça
        "R": (84, 56, 40),      # Sapato marrom
    }

    # Desenho pixel a pixel (16x27): topo calvo, cabelo branco nas laterais, camisa manga curta listrada verticalmente e calça escura
    SPRITE_DATA = [
        "....KKKKKKK.....",
        "...KSSSSSSSK....",
        "..KSSSSSSSSSK...",
        ".KWWSSSSSSSWWK..",
        ".KHWSSSSSSSWHK..",
        ".KWWSSSSSSSWWK..",
        "..KKSSKSSKSSKK..",
        "...KSSSSSSSSK...",
        "....KSJJJJSK....",
        ".....KKKKKK.....",
        ".KKKGCGCBCGCBKK.",
        "KGCGCGCBCGCGCBGK",
        "KGCGCGCGCGCGCBGK",
        "KSSGCGCBCGCGCSSK",
        "KSSGCGCGCGCGCSSK",
        "KKKGCGCBCGCGCBKK",
        "..KKPPPPPPPPKK..",
        "...KPPPPPPPPK...",
        "...KPPPDPPPPK...",
        "...KPPPKPPPPK...",
        "...KPPPKPPPPK...",
        "...KPPPKPPPPK...",
        "...KPPPKPPPPK...",
        "...KRRRKRRRRK...",
        "..KRRRRKRRRRRK..",
        "..KKKKKKKKKKKK..",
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
    pygame.display.set_caption("Professor - Cabelo Lateral Branco e Camisa Listrada")
    clock = pygame.time.Clock()

    professor = Professor(240, 160)
    grupo = pygame.sprite.Group(professor)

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