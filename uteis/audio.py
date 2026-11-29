import pygame

class Audio:
    def __init__(self):
        self.permitida = pygame.mixer.Sound("assets/sons/palavra_permitida.ogg")
        self.proibida = pygame.mixer.Sound("assets/sons/proibidas.ogg")
        self.coracao = pygame.mixer.Sound("assets/sons/coracao.ogg")
        self.raio = pygame.mixer.Sound("assets/sons/raio.ogg")
        self.relogio = pygame.mixer.Sound("assets/sons/relogio.ogg")
        self.sapato = pygame.mixer.Sound("assets/sons/sapato.ogg")
        self.clique = pygame.mixer.Sound("assets/sons/clique.ogg")
        self.dialogo = pygame.mixer.Sound("assets/sons/dialogo.ogg")
        self.porta = pygame.mixer.Sound("assets/sons/porta.ogg")
        self.vitoria = pygame.mixer.Sound("assets/sons/vitoria.ogg")
        self.sem_vida = pygame.mixer.Sound("assets/sons/sem_vida.ogg")
        self.derrota = pygame.mixer.Sound("assets/sons/derrota.wav")

        self.permitida.set_volume(0.5)
        self.proibida.set_volume(0.6)
        self.coracao.set_volume(0.6)
        self.raio.set_volume(0.5)
        self.relogio.set_volume(0.6)
        self.sapato.set_volume(0.6)
        self.clique.set_volume(0.5)
        self.dialogo.set_volume(0.5)
        self.porta.set_volume(0.5)
        self.vitoria.set_volume(0.6)
        self.sem_vida.set_volume(0.6)
        self.derrota.set_volume(0.6)