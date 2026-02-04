import json
import os

# Carregar clientes
if os.path.exists("clientes.json") and os.path.getsize("clientes.json") > 0:
    with open("clientes.json", "r") as arquivo:
        clientes = json.load(arquivo)
else:
    clientes = {}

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

    with open("clientes.json", "w") as arquivo:
        json.dump(clientes, arquivo, indent=4, ensure_ascii=False)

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
            print("\nCliente encontrado:")
            print("Nome:", cliente["nome"])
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
        for id_cliente, cliente in clientes.items():
            print(f"\nID: {id_cliente}")
            print("Nome:", cliente["nome"])
            print("Idade:", cliente["idade"])
            print("Cidade:", cliente["cidade"])
            print("Estado:", cliente["estado"])

# OPÇÃO 4 - DELETAR
elif opcao == "4":
    if not clientes:
        print("\nNenhum cliente cadastrado.")
    else:
        id_cliente = input("Digite o ID do cliente que deseja deletar: ")

        if id_cliente in clientes:
            confirm = input(
                f"Tem certeza que deseja deletar {clientes[id_cliente]['nome']}? (s/n): "
            )
            if confirm.lower() == "s":
                del clientes[id_cliente]
                with open("clientes.json", "w") as arquivo:
                    json.dump(clientes, arquivo, indent=4, ensure_ascii=False)
                print("\nCliente deletado com sucesso!")
            else:
                print("\nOperação cancelada.")
        else:
            print("\nCliente não encontrado.")

# OPÇÃO 5 - ATUALIZAR
elif opcao == "5":
    if not clientes:
        print("\nNenhum cliente cadastrado.")
    else:
        id_cliente = input("Digite o ID do cliente que deseja atualizar: ")

        if id_cliente in clientes:
            cliente = clientes[id_cliente]

            print("\nDeixe em branco para manter o valor atual")
            nome = input(f"Nome ({cliente['nome']}): ")
            idade = input(f"Idade ({cliente['idade']}): ")
            cidade = input(f"Cidade ({cliente['cidade']}): ")
            estado = input(f"Estado ({cliente['estado']}): ")

            if nome:
                cliente["nome"] = nome
            if idade:
                cliente["idade"] = idade
            if cidade:
                cliente["cidade"] = cidade
            if estado:
                cliente["estado"] = estado

            with open("clientes.json", "w") as arquivo:
                json.dump(clientes, arquivo, indent=4, ensure_ascii=False)

            print("\nCliente atualizado com sucesso!")
        else:
            print("\nCliente não encontrado.")

else:
    print("\nOpção inválida.")

