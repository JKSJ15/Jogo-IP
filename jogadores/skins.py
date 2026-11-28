from jogadores.jogador1 import Treinador1
from jogadores.jogador2 import Treinadora1
from jogadores.jogador3 import Treinadora2
from jogadores.jogador4 import Treinador2

# lista de skins que o jogador pode escolher: (nome mostrado na tela, classe do sprite)
SKINS = [
    ("Estudante 1", Treinador1),
    ("Estudante 2", Treinadora1),
    ("Estudante 3", Treinadora2),
    ("Estudante 4", Treinador2),
]


# devolve as imagens (virada para a direita e para a esquerda) de uma skin
def carregar_skin(indice, escala):
    sprite = SKINS[indice][1](0, 0, scale=escala)
    return sprite.image_right, sprite.image_left