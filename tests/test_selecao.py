from selecao import selecionar_noticia_aleatoria


def test_selecao_lista_vazia():
    noticias = []
    resultado = selecionar_noticia_aleatoria(noticias)

    assert resultado is None


def test_selecao_unica_noticia():
    noticia_unica = [
        {
            "id": 1,
            "titulo": "Universidade oferece bolsas gratuitas",
            "sentimento": "positivo",
        }
    ]
    resultado = selecionar_noticia_aleatoria(noticia_unica)

    assert resultado == noticia_unica[0]


def test_selecao_multiplas_noticias():
    noticias = [
        {"id": 1, "titulo": "Notícia A"},
        {"id": 2, "titulo": "Notícia B"},
        {"id": 3, "titulo": "Notícia C"},
    ]
    resultado = selecionar_noticia_aleatoria(noticias)

    assert resultado in noticias
