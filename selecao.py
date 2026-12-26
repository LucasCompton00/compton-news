import random


def selecionar_noticia_aleatoria(noticias: list[dict]) -> dict | None:
    if not noticias:
        return None

    return random.choice(noticias)
