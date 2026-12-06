import random

produtos_registrados = []
CARRINHO = []
valor_total = 0

while True:
    print("\n----- CAIXA DE SUPERMERCADO -----")
    print("1. Cadastrar produto ao sistema")
    print("2. Registrar compra")
    print("3. Remover produto")
    print("4. Finalizar compra")

    opcao = input("\nDigite a opção desejada: ")

    if opcao == "1":        #CADASTRAR PRODUTOS NO SISTEMA
        while True:
            codigo = input("\nCódigo do produto (ou sair): ").strip()
            if codigo.lower() == "sair":
                break

            """ ADICIONAR UM TRATAMENTO DE ERRO QUANDO INSERIR UM CÓDIGO DECIMAL/INVÁLIDO """
            
            nome = input("Nome do produto: ").strip().title()
            preco = float(input("Preço (Ex.: 5.99): ").replace(",", "."))
            produtos_registrados.append({"codigo": codigo, "nome": nome, "preco": preco})

            print("\n--- Produtos registrados ---")
            for i in produtos_registrados:
                print(f"[{i['codigo']}] {i['nome']} - R${i['preco']:.2f}")

    elif opcao == "2":      #REGISTRAR COMPRA
        while True:
            item_codigo = input("\nCódigo do produto (ou sair): ").strip()
            if item_codigo.lower() == "sair":
                break

            for i in produtos_registrados:
                if item_codigo == i['codigo']:
                    #qtd = float(input("Quantidade: "))
                    #CARRINHO.append(f"{qtd}x - #{i['codigo']} | {i['nome']} - R${i['preco']:.2f}")

                    item_codigo, item_nome, item_preco = i['codigo'], i['nome'], i['preco']
                    item = f"#{i['codigo']} - {i['nome']} R${i['preco']:.2f}"
                    item_carrinho = {"codigo_registro": item_codigo, "registro_item": item, "preco_item": preco}
                    CARRINHO.append(item_carrinho)
                    #CARRINHO.append(item_carrinho['registro_item'])

                    #CARRINHO.append(f"#{item_codigo} - {item_nome} R${item_preco:.2f}")

                    valor_total += preco
                    print("\n--- CARRINHO ---")
                    for c in CARRINHO:
                        print(c['registro_item'])
                    break

                elif item_codigo != i['codigo'] and i == produtos_registrados[-1]:
                    print("\nProduto não encontrado!")


    elif opcao == "3":      #REMOVER PRODUTOS DO CARRINHO
        while True:
            print("\n--- REMOVER PRODUTO ---")
            for c in CARRINHO:
                print(c['registro_item'])

            item_apagar = input("\nCódigo do produto (ou sair): ")
            if item_apagar.lower() == "sair":
                break

            for i in CARRINHO:
                if item_apagar == i['codigo_registro']:
                    CARRINHO.remove(i)
                    valor_total -= i['preco_item']

    elif opcao == "4":      #FINALIZAR COMPRA
        while True:
            print("--- FINALIZAR COMPRA ---")
            for i in CARRINHO:
                print(i['registro_item'])

            print(f"\nPreço Total: {valor_total:.2f}")

            print("\nFORMAS DE PEGAMENTO:")
            print("1. Pix\n2. Crédito\n3. Débito\n4. SLA")
            forma_pagamento = input("Opção desejada: ")
            print("")
            if forma_pagamento == "1":
                print("Pix: CÓDIGO AQUI\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO
                break
            if forma_pagamento == "2":
                print("Crédito: CÓDIGO AQUI\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO
                break
            if forma_pagamento == "3":
                print("Débito: CÓDIGO AQUI\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO
                break
            if forma_pagamento == "4":
                print("SLA: CÓDIGO AQUI\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO     
                break

            else:
                print("Selecione um método válido!")


    else:                   #OPÇÃO INVÁLIDA
        print("\nOpção Inválida!\nEscolha uma das opções listadas!")