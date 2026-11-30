# StockFlow API

API RESTful desenvolvida em **Python** com **FastAPI**, **SQLAlchemy** e **SQLite** para gerenciamento de estoque, cadastro e autenticação de usuários via **JWT (Bearer Token)**, controle de entradas e saídas com validação de saldo e suíte de testes automatizados com **pytest**.

---

## Sumário

- [Sobre o Projeto](#sobre-o-projeto)
- [Arquitetura e Estrutura de Pastas](#arquitetura-e-estrutura-de-pastas)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Funcionalidades e Regras de Negócio](#funcionalidades-e-regras-de-negócio)
- [Endpoints da API](#endpoints-da-api)
- [Como Executar Localmente](#como-executar-localmente)
- [Testes Automatizados](#testes-automatizados)
- [Demonstração](#demonstração)
- [Próximos Passos](#próximos-passos)

---

## Sobre o Projeto

O **StockFlow API** foi construído como um projeto prático de backend focado em boas práticas de desenvolvimento de APIs REST, modelagem relacional, segurança e testes automatizados.

A aplicação resolve os fluxos essenciais de um sistema de controle de estoque:
- Proteção das operações de inventário por autenticação de usuários.
- Cadastro e consulta de produtos com validação rigorosa de entrada e saída de dados.
- Movimentação controlada de estoque (`in` e `out`), impedindo inconsistências como saldo negativo.

---

## Arquitetura e Estrutura de Pastas

```text
stockflow-api/
├── app/
│   ├── __init__.py
│   ├── database.py      # Configuração da engine SQLite, SessionLocal e dependência get_db
│   ├── main.py          # Instância do FastAPI, autenticação OAuth2/JWT e rotas da API
│   ├── models.py        # Modelos ORM SQLAlchemy (User e Product)
│   ├── schemas.py       # Schemas Pydantic para validação de payloads e respostas
│   └── security.py      # Hash de senhas (pwdlib) e geração/validação de tokens JWT
├── tests/
│   ├── conftest.py      # Fixtures do pytest e banco SQLite isolado para testes
│   └── test_stockflow.py# Testes automatizados de autenticação, CRUD e regras de negócio
├── docs/                # Capturas de tela para documentação (opcional)
├── .gitignore
├── requirements.txt
└── README.md