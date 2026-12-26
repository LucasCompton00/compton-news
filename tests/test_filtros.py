import pytest

from filtros import filtrar_por_sentimento
from sentimento import Sentimento


@pytest.mark.parametrize(
    "sentimento, ids_esperados",
    [
        (Sentimento.POSITIVO, [1, 4]),
        (Sentimento.NEGATIVO, [2]),
        (Sentimento.NEUTRO, [3]),
    ],
)
def test_filtrar_por_sentimento(sentimento, ids_esperados):
    noticias = [
        {"id": 1, "sentimento": "positivo"},
        {"id": 2, "sentimento": "negativo"},
        {"id": 3, "sentimento": "neutro"},
        {"id": 4, "sentimento": "positivo"},
    ]
    resultado = filtrar_por_sentimento(noticias, sentimento)

    assert isinstance(resultado, list)
    assert [item["id"] for item in resultado] == ids_esperados


def test_sentimento_invalido():
    noticias = [
        {"id": 1, "sentimento": "positivo"},
        {"id": 2, "sentimento": "negativo"},
    ]
    resultado = filtrar_por_sentimento(noticias, "inexistente")
    assert resultado == []


def test_filtrar_lista_vazia():
    noticias = []
    resultado = filtrar_por_sentimento(noticias, Sentimento.POSITIVO)
    assert resultado == []
