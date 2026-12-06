import random

produtos_registrados = []
carrinho = []
valor_total = 0

while True:
    print("\n----- CAIXA DE SUPERMERCADO -----")
    print("1. Cadastrar produto ao sistema")
    print("2. Registrar compra")
    print("3. Remover produto")
    print("4. Finalizar compra")
    opcao = input("\nDigite a opção desejada: ").strip().replace("0", "")

    if opcao == "1":        #CADASTRAR PRODUTOS NO SISTEMA
        while True:
            codigo = input("\nCódigo do produto (ou sair): ").strip()
            if codigo.lower() == "sair":
                break

            """ ADICIONAR UM TRATAMENTO DE ERRO QUANDO INSERIR UM CÓDIGO DECIMAL/INVÁLIDO """

            if codigo == produtos_registrados['codigo']:
                print("Esse código já existe!")
            
            nome = input("Nome do produto: ").strip().title()
            preco = float(input("Preço (Ex.: 5.99): ").replace(",", "."))
            produtos_registrados.append({"codigo": codigo, "nome": nome, "preco": preco})

            #if codigo in produtos_registrados[0:['codigo']] == True:
                #print("Esse código já existe!")
                #pass

            print("\n--- Produtos registrados ---")
            for i in produtos_registrados:
                print(f"[{i['codigo']}] {i['nome']} - R${i['preco']:.2f}")

    elif opcao == "2":      #REGISTRAR COMPRA
        while True:
            if produtos_registrados == []:
                print("\nRegistre produtos no sistema!")
                break

            item_codigo = input("\nCódigo do produto (ou sair): ").strip()
            if item_codigo.lower() == "sair":
                break

            for i in produtos_registrados:
                if item_codigo == i['codigo']:
                    #qtd = float(input("Quantidade: "))
                    #carrinho.append(f"{qtd}x - #{i['codigo']} | {i['nome']} - R${i['preco']:.2f}")

                    item_codigo, item_nome, item_preco = i['codigo'], i['nome'], i['preco']
                    item = f"#{i['codigo']} - {i['nome']} R${i['preco']:.2f}"
                    item_carrinho = {"codigo_registro": item_codigo, "registro_item": item, "preco_item": preco}
                    carrinho.append(item_carrinho)
                    #carrinho.append(item_carrinho['registro_item'])

                    #carrinho.append(f"#{item_codigo} - {item_nome} R${item_preco:.2f}")

                    valor_total += item_preco
                    print("\n--- carrinho ---")
                    for c in carrinho:
                        print(c['registro_item'])
                    break

                elif item_codigo != i['codigo'] and i == produtos_registrados[-1]:
                    print("\nProduto não encontrado!")


    elif opcao == "3":      #REMOVER PRODUTOS DO CARRINHO
        while True:
            if carrinho == []:
                print("Carrinho Vazio!")
                break

            print("\n--- REMOVER PRODUTO ---")
            for c in carrinho:
                print(c['registro_item'])

            item_apagar = input("\nCódigo do produto (ou sair): ").strip()
            if item_apagar.lower() == "sair":
                break

            else:
                for i in carrinho:
                    if item_apagar == i['codigo_registro']:
                        carrinho.remove(i)
                        valor_total -= i['preco_item']
                        break
                print("Digite um código válido!")

    elif opcao == "4":      #FINALIZAR COMPRA
        print("--- FINALIZAR COMPRA ---")
        for i in carrinho:
            print(i['registro_item'])
        if carrinho == []:
            print("Carrinho Vazio!")
        print(f"\nPreço Total: {valor_total:.2f}")

        while True:
            if carrinho == []:
                break
            print("\nFORMAS DE PAGAMENTO:")
            print("1. Pix\n2. Crédito\n3. Débito\n4. SLA")

            forma_pagamento = input("Opção desejada: ").strip()
            print("")
            
            if forma_pagamento == "1":
                print(f"Pix: {random.randint(100000, 999999)}\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO
                carrinho.clear()
                valor_total = 0
                break
            
            elif forma_pagamento == "2":
                print(f"Crédito: {random.randint(100000, 999999)}\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO
                carrinho.clear()
                valor_total = 0
                break
            
            elif forma_pagamento == "3":
                print(f"Débito: {random.randint(100000, 999999)}\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO
                carrinho.clear()
                valor_total = 0
                break
            
            elif forma_pagamento == "4":
                print(f"SLA: {random.randint(100000, 999999)}\n")
                #GERAR CÓDIGO COM O RANDOM, OU OUTRO MÉTODO  
                carrinho.clear()
                valor_total = 0   
                break

            else:
                print("Selecione um método válido!")


    else:                   #OPÇÃO INVÁLIDA
        print("\nOpção Inválida!\nEscolha uma das opções listadas!")