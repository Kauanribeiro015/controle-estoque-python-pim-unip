# Controle de estoque em Python

Desenvolvemos este sistema de terminal em equipe no **PIM I de Análise e Desenvolvimento de Sistemas da UNIP**. O programa cadastra produtos, lista o estoque e calcula o valor de cada venda. Antes de atualizar o saldo, ele verifica se há unidades suficientes.

## Exemplo de venda

Imagine uma loja com cinco unidades de xampu a R$ 12,50 cada. Cada um dos dois clientes quer comprar três unidades.

| Operação | Resultado | Saldo |
| --- | --- | ---: |
| Cadastro de cinco unidades | Produto disponível | 5 |
| Venda de três unidades | Venda de R$ 37,50 confirmada | 2 |
| Nova tentativa de vender três | Estoque insuficiente | 2 |

A [função de venda](src/controle_estoque.py#L96-L117) interrompe a operação antes de alterar o estoque quando a quantidade pedida supera o saldo. Assim, a segunda tentativa mantém as duas unidades disponíveis.

## Como executar

O projeto usa apenas a biblioteca padrão do **Python 3.10 ou superior**. No terminal, execute os comandos a seguir.

```bash
git clone https://github.com/Kauanribeiro015/controle-estoque-python-pim-unip.git
cd controle-estoque-python-pim-unip
python src/controle_estoque.py
```

Se o comando no seu sistema for `python3`, use `python3 src/controle_estoque.py`. No Windows, também é possível usar `py -3 src\controle_estoque.py`.

## Como reproduzir a venda

1. Escolha `1` e cadastre `Xampu` com preço `12,50` e quantidade `5`.
2. Escolha `3`, digite `xampu` e venda `3` unidades.
3. Repita a venda. O programa deve exibir `Estoque insuficiente para realizar a venda.`
4. Escolha `2` e confira o saldo de duas unidades. Use `4` para sair.

Os produtos ficam na memória durante a execução. Ao abrir o programa novamente, o estoque começa vazio.

## Outras regras do sistema

- [Busca por nome](src/controle_estoque.py#L52-L68) — `Xampu` e `xampu` identificam o mesmo produto. O programa impede o cadastro duplicado.
- [Validação de entradas](src/controle_estoque.py#L15-L49) — o preço aceita ponto ou vírgula. O cadastro permite estoque inicial zero e a venda exige uma quantidade inteira positiva.

Projeto acadêmico independente, sem vínculo oficial com a UNIP ou com as empresas estudadas no PIM.

[Outros projetos de Kauan Ribeiro](https://github.com/Kauanribeiro015)
