# 📚 Sistema de Biblioteca

Sistema de gerenciamento de biblioteca desenvolvido em Python puro, sem dependências externas.

## Funcionalidades

- Cadastrar, listar, buscar e remover livros
- Registrar empréstimos e devoluções
- Persistência de dados em JSON
- Cobertura de testes com pytest

## Como executar

```bash
# Clonar o repositório
git clone https://github.com/josielap/biblioteca-python
cd biblioteca-python

# Executar o sistema
python main.py

# Executar os testes
pip install pytest
pytest test_library.py -v
```

## Estrutura do projeto

```
biblioteca-python/
├── models.py        # Entidades: Book e Loan
├── library.py       # Lógica de negócio
├── main.py          # Interface de linha de comando
├── test_library.py  # Testes automatizados
└── data.json        # Gerado automaticamente ao usar o sistema
```

## Tecnologias

- Python 3.10+
- `dataclasses` para modelagem de dados
- `json` para persistência
- `pytest` para testes

## Conceitos aplicados

- Separação de responsabilidades (models / business logic / UI)
- Persistência de dados
- Tratamento de erros com exceções
- Testes unitários
