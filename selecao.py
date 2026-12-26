import random


def selecionar_noticia_aleatoria(noticias):
    if not noticias:
        return None

    return random.choice(noticias)
