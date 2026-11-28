import pygame
import sys


class Treinadora2(pygame.sprite.Sprite):
    PALETTE = {
        ".": None,              # Transparente
        "K": (24, 24, 24),      # Contorno
        "H": (44, 30, 26),      # Cabelo crespo escuro
        "D": (68, 46, 40),      # Textura do cabelo
        "S": (140, 88, 56),     # Pele negra
        "B": (104, 62, 38),     # Sombra da pele
        "T": (42, 42, 48),      # Camiseta preta
        "R": (224, 48, 48),     # Símbolo vermelho / Tênis
        "M": (112, 72, 48),     # Alças da mochila
        "P": (32, 32, 38),      # Saia escura
        "W": (248, 248, 248),   # Detalhe do tênis
    }

    SPRITE_DATA = [
        ".KKK........KKK.",
        "KHHHK.KKKK.KHHHK",
        "KHDHHKHHHHKHHDHK",
        ".KKKHHHHHHHHKKK.",
        "..KHDDDDDDDDHK..",
        "..KHSSSSSSSSHK..",
        "..KSSKSSSSKSSK..",
        "..KSSKSSSSKSSK..",
        "...KBBBBBBBBK...",
        "....KKKKKKKK....",
        "..KKTTTTTTTTKK..",
        ".KTTMTTTRRTTTMK.",
        ".KSSTTTTRRTTSSK.",
        ".KSSTTTTTTTTSSK.",
        "..KKPPPPPPPPKK..",
        "..KPPPPPPPPPPK..",
        "..KKKKKKKKKKKK..",
        "...KSSSK.KSSSK..",
        "...KSSSK.KSSSK..",
        "...KBBBK.KBBBK..",
        "...KRRRK.KRRRK..",
        "..KWWRRK.KRRWWK.",
        "..KKKKKK.KKKKKK.",
        "................",
    ]

    def __init__(self, x, y, scale=4, speed=3):
        super().__init__()
        w, h = 16, 24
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
    pygame.display.set_caption("Treinadora 2")
    clock = pygame.time.Clock()

    jogadora = Treinadora2(240, 160)
    grupo = pygame.sprite.Group(jogadora)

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