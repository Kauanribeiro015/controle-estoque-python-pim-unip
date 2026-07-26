# Sistema de Controle de Estoque em Python

Projeto acadêmico desenvolvido no primeiro semestre do curso de Análise e
Desenvolvimento de Sistemas da Universidade Paulista (UNIP).

O programa apresenta uma aplicação de terminal para controlar produtos e
registrar vendas, aplicando conceitos introdutórios de lógica de programação
com Python.

> Projeto acadêmico independente. Este repositório não representa um software
> oficial da UNIP nem de empresas estudadas durante o PIM.

## Funcionalidades

- Cadastro de produtos com nome, preço e quantidade;
- consulta dos produtos disponíveis;
- busca de produtos pelo nome;
- registro de vendas;
- atualização automática do estoque;
- verificação de estoque insuficiente;
- validação de valores e entradas digitadas.

## Tecnologias

- Python 3.10 ou superior;
- biblioteca padrão do Python, sem dependências externas.

## Estrutura do projeto

```text
controle-estoque-python-pim-unip/
├── README.md
├── .gitignore
└── src/
    └── controle_estoque.py
```

## Como executar

Clone o repositório:

```bash
git clone https://github.com/Kauanribeiro015/controle-estoque-python-pim-unip.git
cd controle-estoque-python-pim-unip
```

Execute o sistema:

```bash
python src/controle_estoque.py
```

No Windows, também é possível usar:

```powershell
py -3 src\controle_estoque.py
```

## Fluxo de uso

1. Escolha a opção `1` para cadastrar um produto.
2. Use a opção `2` para consultar o estoque.
3. Escolha a opção `3` para registrar uma venda.
4. Use a opção `4` para encerrar o programa.

Os produtos são informados durante a execução do sistema e nenhum dado real ou
confidencial é distribuído neste repositório.
