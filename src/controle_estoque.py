"""Sistema simples de controle de estoque executado pelo terminal."""

produtos = []


def exibir_menu():
    """Exibe o menu principal do sistema."""
    print("\n--- MENU DO ESTOQUE ---")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Vender produto")
    print("4 - Sair")


def ler_texto(mensagem):
    """Lê um texto obrigatório."""
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("O valor não pode ficar vazio.")


def ler_numero_decimal(mensagem):
    """Lê um número decimal maior ou igual a zero."""
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor < 0:
                print("Digite um valor maior ou igual a zero.")
                continue
            return valor
        except ValueError:
            print("Digite um número válido.")


def ler_inteiro_positivo(mensagem, permitir_zero=True):
    """Lê um número inteiro positivo, opcionalmente aceitando zero."""
    while True:
        try:
            valor = int(input(mensagem))
            limite = 0 if permitir_zero else 1
            if valor < limite:
                comparacao = "maior ou igual a zero" if permitir_zero else "maior que zero"
                print(f"Digite um número inteiro {comparacao}.")
                continue
            return valor
        except ValueError:
            print("Digite um número inteiro válido.")


def encontrar_produto(nome_procurado):
    """Procura um produto pelo nome e retorna o dicionário encontrado."""
    for produto in produtos:
        if produto["nome"].casefold() == nome_procurado.casefold():
            return produto
    return None


def cadastrar_produto():
    """Cadastra um novo produto na lista de estoque."""
    nome = ler_texto("Nome do produto: ")

    if encontrar_produto(nome) is not None:
        print("Já existe um produto cadastrado com esse nome.")
        return

    preco = ler_numero_decimal("Preço do produto: R$ ")
    quantidade = ler_inteiro_positivo("Quantidade em estoque: ")

    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade,
    }
    produtos.append(produto)
    print("Produto cadastrado com sucesso!")


def listar_produtos():
    """Lista todos os produtos cadastrados."""
    print("\n--- PRODUTOS CADASTRADOS ---")

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    for indice, produto in enumerate(produtos, start=1):
        print(
            f"{indice}. Nome: {produto['nome']} | "
            f"Preço: R$ {produto['preco']:.2f} | "
            f"Estoque: {produto['quantidade']}"
        )


def vender_produto():
    """Registra uma venda e atualiza a quantidade em estoque."""
    nome_venda = ler_texto("Digite o nome do produto vendido: ")
    produto = encontrar_produto(nome_venda)

    if produto is None:
        print("Produto não encontrado.")
        return

    quantidade_venda = ler_inteiro_positivo(
        "Quantidade vendida: ",
        permitir_zero=False,
    )

    if quantidade_venda > produto["quantidade"]:
        print("Estoque insuficiente para realizar a venda.")
        return

    produto["quantidade"] -= quantidade_venda
    total = quantidade_venda * produto["preco"]
    print(f"Venda realizada com sucesso! Total: R$ {total:.2f}")
    print(f"Estoque atualizado: {produto['quantidade']} unidade(s).")


def executar_sistema():
    """Mantém o sistema em execução até que o usuário escolha sair."""
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            vender_produto()
        elif opcao == "4":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    try:
        executar_sistema()
    except (EOFError, KeyboardInterrupt):
        print("\nEncerrando o sistema...")
