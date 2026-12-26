from sentimento import Sentimento


def filtrar_por_sentimento(noticias: list[dict], sentimento: Sentimento) -> list[dict]:

    if sentimento not in Sentimento:
        return []

    noticias_filtradas = []

    for noticia in noticias:
        if noticia["sentimento"] == sentimento:
            noticias_filtradas.append(noticia)

    return noticias_filtradas
