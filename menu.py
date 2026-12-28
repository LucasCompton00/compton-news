def exibir_menu() -> str:
    print("""
        ☕ COMPTON NEWS

        [1] Notícias positivas
        [2] Notícias neutras
        [3] Notícias negativas
        [4] Notícia aleatória de qualquer sentimento
        [0] Sair
    """)

    opcao = input("Como deseja começar seu dia? ").strip()

    return opcao


def exibir_noticia(noticia: dict) -> None:
    print("=" * 50)
    print(noticia["titulo"])
    print(f"Categoria: {noticia['categoria']}")
    print(noticia["resumo"])
    print(f"Fonte: {noticia['fonte']}")
    print("=" * 50)
