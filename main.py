from noticias import noticias
from filtros import filtrar_por_sentimento
from selecao import selecionar_noticia_aleatoria
from sentimento import Sentimento
from menu import exibir_menu, exibir_noticia


def main() -> None:

    # Mapeia as opções do menu aos sentimentos.
    sentimentos_por_opcao = {
        "1": Sentimento.POSITIVO,
        "2": Sentimento.NEUTRO,
        "3": Sentimento.NEGATIVO,
    }

    while True:
        opcao = exibir_menu()

        # Encerra a aplicação.
        if opcao == "0":
            print("Até logo!")
            break

        # Utiliza todas as notícias disponíveis.
        if opcao == "4":
            resultados = noticias

        # Filtra conforme o sentimento escolhido.
        elif opcao in sentimentos_por_opcao:
            sentimento = sentimentos_por_opcao[opcao]

            resultados = filtrar_por_sentimento(noticias, sentimento)

        else:
            print("Opção inválida.")
            continue

        # Seleciona apenas uma notícia.
        noticia = selecionar_noticia_aleatoria(resultados)

        if noticia is None:
            print("Nenhuma notícia encontrada.")
            continue

        exibir_noticia(noticia)


if __name__ == "__main__":
    main()
