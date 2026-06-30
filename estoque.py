
current_stock = {
    "Eu sou a lenda": {"quantidade": 10, "preco": 15.00},
    "Senhor dos aneis": {"quantidade": 5, "preco": 20.00},
    "Revolucao dos bichos": {"quantidade": 3, "preco": 25.00}
}

while True:
    print("\n--- GESTÃO DE ESTOQUE DATACODE ---")
    print("1. Visualizar Estoque")
    print("2. Entrada de Produto (Abastecer)")
    print("3. Saída de Produto (Vender)")
    print("4. Encerrar Programa")
    
    option = int(input("Escola uma opção, digite um número: "))

    if option == 1:
        print("\n--- PRODUTOS EM ESTOQUE ---")
        for product, info in current_stock.items():
            print(f"Nome: {product} | Qtd: {info['quantidade']} | Preço: R${info['preco']:.2f}")
            
    elif option == 2:
        print("\n--- ENTRADA DE PRODUTO ---")
        nome = input("Digite o nome do produto: ").strip().capitalize()
        
        if nome in current_stock:
            try:
                qtd_entrada = int(input(f"Quantas unidades de {nome} deseja adicionar? "))
                if qtd_entrada > 0:
                    current_stock[nome]["quantidade"] += qtd_entrada
                    print(f"Estoque atualizado! Novo saldo de {nome}: {current_stock[nome]['quantidade']}")
                else:
                    print("Quantidade deve ser maior que zero.")
            except ValueError:
                print("Por favor, digite um número inteiro válido.")
        else:
            print("Produto não cadastrado no sistema!")

    elif option == 3:
        print("\n--- SAÍDA DE PRODUTO ---")
        nome = input("Digite o nome do produto: ").strip().capitalize()
        
        if nome in current_stock:
            try:
                qtd_saida = int(input(f"Quantas unidades de {nome} deseja retirar? "))
                
                if qtd_saida <= 0:
                    print("Quantidade deve ser maior que zero.")
                elif qtd_saida > current_stock[nome]["quantidade"]:
                    print(f"Erro: Quantidade insuficiente! Estoque atual: {current_stock[nome]['quantidade']}")
                else:
                    current_stock[nome]["quantidade"] -= qtd_saida
                    print(f"Saída registrada! Novo saldo de {nome}: {current_stock[nome]['quantidade']}")
            except ValueError:
                print("Por favor, digite um número inteiro válido.")
        else:
            print("Produto não cadastrado no sistema!")

    elif option == 4:
        print("Encerrando o sistema de gestão de estoque. Até logo!")
        break
        
    else:
        print("Opção inválida! Escolha um número de 1 a 4.")