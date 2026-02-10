from utils import carregar_clientes, salvar_clientes

clientes = carregar_clientes()

print("=== MENU ===")
print("1 - Cadastrar cliente")
print("2 - Buscar cliente")
print("3 - Listar clientes")
print("4 - Deletar cliente")
print("5 - Atualizar cliente")

opcao = input("Escolha uma opção: ")

# OPÇÃO 1 - CADASTRAR
if opcao == "1":
    nome = input("Nome: ")
    idade = input("Idade: ")
    cidade = input("Cidade: ")
    estado = input("Estado: ")

    if clientes:
        novo_id = str(int(max(clientes.keys())) + 1)
    else:
        novo_id = "1"

    clientes[novo_id] = {
        "nome": nome,
        "idade": idade,
        "cidade": cidade,
        "estado": estado
    }

    salvar_clientes(clientes)

    print("\nCliente cadastrado com sucesso!")
    print("ID do cliente:", novo_id)

# OPÇÃO 2 - BUSCAR
elif opcao == "2":
    if not clientes:
        print("\nNenhum cliente cadastrado.")
    else:
        id_cliente = input("Digite o ID do cliente: ")

        if id_cliente in clientes:
            cliente = clientes[id_cliente]
            print("\nNome:", cliente["nome"])
            print("Idade:", cliente["idade"])
            print("Cidade:", cliente["cidade"])
            print("Estado:", cliente["estado"])
        else:
            print("\nCliente não encontrado.")
# OPÇÃO 3 - LISTAR
elif opcao == "3":
    if not clientes:
        print("\nNenhum cliente cadastrado.")
    else:
        print("\n=== LISTA DE CLIENTES ===")
        for id_cliente, dados in clientes.items():
            print(f"\nID: {id_cliente}")
            print("Nome:", dados["nome"])
            print("Idade:", dados["idade"])
            print("Cidade:", dados["cidade"])
            print("Estado:", dados["estado"])
# OPÇÃO 5 - ATUALIZAR CLIENTE
elif opcao == "5":
    if not clientes:
        print("\nNenhum cliente cadastrado.")
    else:
        id_cliente = input("Digite o ID do cliente a atualizar: ")

        if id_cliente in clientes:
            cliente = clientes[id_cliente]

            print("\nDeixe em branco para manter o valor atual.")

            novo_nome = input(f"Nome ({cliente['nome']}): ")
            nova_idade = input(f"Idade ({cliente['idade']}): ")
            nova_cidade = input(f"Cidade ({cliente['cidade']}): ")
            novo_estado = input(f"Estado ({cliente['estado']}): ")

            if novo_nome:
                cliente["nome"] = novo_nome
            if nova_idade:
                cliente["idade"] = nova_idade
            if nova_cidade:
                cliente["cidade"] = nova_cidade
            if novo_estado:
                cliente["estado"] = novo_estado

            salvar_clientes(clientes)

            print("\nCliente atualizado com sucesso!")
        else:
            print("\nCliente não encontrado.")
