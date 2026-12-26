# ☕ Compton News
[![Python Tests](https://github.com/LucasCompton00/compton-news/actions/workflows/tests.yml/badge.svg)](https://github.com/LucasCompton00/compton-news/actions/workflows/tests.yml)
Aplicação em Python para seleção de notícias com base
nas preferências de sentimento do leitor.

## Sobre o projeto

O Compton News nasceu da ideia de oferecer uma experiência
personalizada de leitura de notícias, permitindo ao usuário
começar o dia com conteúdos positivos.

A versão atual utiliza notícias fictícias e permite filtrar
e selecionar aleatoriamente uma notícia no terminal.

## Funcionalidades

- Filtragem por sentimento.
- Seleção aleatória de notícias.
- Padronização de sentimentos com StrEnum.
- Tratamento de listas vazias.
- Testes automatizados com pytest.

## Tecnologias

- Python 3.14
- Pytest
- Git

## Como executar

Na raiz do projeto:

```bash
python3 main.py
```

## Como executar os testes

Crie e ative um ambiente virtual no macOS ou Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências de desenvolvimento:

```bash
python -m pip install -r requirements-dev.txt
```

Execute os testes:

```bash
python -m pytest -v
```

## Roadmap

- [x] Estrutura inicial de dados
- [x] Filtragem por sentimento
- [x] Seleção aleatória
- [x] Enumerações e Type Hints
- [x] Testes automatizados
- [ ] Menu interativo
- [ ] Persistência em JSON
- [ ] Integração com APIs de notícias
- [ ] Banco de dados PostgreSQL
- [ ] Sistema de recomendação

## Autor

Lucas Emanuel Compton Queiroz

Estudante de Ciência da Computação com interesse
em desenvolvimento back-end e engenharia de dados.