from noticias import noticias
from filtros import filtrar_por_sentimento


def main():
    sentimento = "positivo"
    resultados = filtrar_por_sentimento(noticias, sentimento)

    print("☕ COMPTON NEWS")

    if not resultados:
        print("Nenhuma notícia encontrada.")
        return

    print(f"Sentimento selecionado: {sentimento}")
    print(f"Notícias encontradas: {len(resultados)}")

    for resultado in resultados:
        print(f"""
        {resultado["titulo"]}
        {resultado["resumo"]}
        Fonte: {resultado["fonte"]}
        """)


if __name__ == "__main__":
    main()
