from noticias import noticias
from filtros import filtrar_por_sentimento
from selecao import selecionar_noticia_aleatoria
from sentimento import Sentimento


def main() -> None:
    sentimento = Sentimento.POSITIVO

    resultados = filtrar_por_sentimento(noticias, sentimento)
    noticia = selecionar_noticia_aleatoria(resultados)

    print("☕ COMPTON NEWS")

    if noticia is None:
        print("Nenhuma notícia encontrada.")
        return

    print(f"Sentimento selecionado: {sentimento}")
    print(f"Notícias encontradas: {len(resultados)}")

    print(f"""
    {noticia["titulo"]}

    {noticia["resumo"]}

    Fonte: {noticia["fonte"]}
    """)


if __name__ == "__main__":
    main()
