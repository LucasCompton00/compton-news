def filtrar_por_sentimento(noticias, sentimento):
    sentimentos_permitidos = ["positivo", "neutro", "negativo"]

    if sentimento not in sentimentos_permitidos:
        return []

    noticias_filtradas = []

    for noticia in noticias:
        if noticia["sentimento"] == sentimento:
            noticias_filtradas.append(noticia)

    return noticias_filtradas
