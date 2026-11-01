lista_contas = []

def criar_conta(nome, idade, saldo):
    while True:

        opc = input("Deseja criar uma conta?: ")
        if opc.lower() == "sim":

            nome = input("Digite o nome do titular da conta: ")
            idade = int(input("Digite a idade do titular da conta: ")) 
            saldo = float(input("Digite o saldo da conta: "))

            conta = {"nome": nome, "idade": idade, "saldo": saldo}
            
            lista_contas.append(conta)
            print(f"Conta {conta['nome']} criada com sucesso!")

        else:
            print("Operação cancelada.")
            break

def depositar(nome, valor):
    while True:
        opc = input("Deseja realizar um depósito?: ")
        if opc.lower() == "sim":
            conta_procurar = input("Digite o nome da conta para depósito: ")
            for conta in lista_contas:
                if conta["nome"] == conta_procurar:
                    valor = float(input("Digite o valor do depósito: "))
                    conta["saldo"] += valor

                    print(f"Depósito de {valor} realizado com sucesso na conta {conta['nome']}! \nSaldo atual: {conta['saldo']}")
                    break
                else:
                    print(f"Usuário {conta_procurar} não encontrado.")
        else:
            print("Operação cancelada.")
            break

def sacar(nome, valor):
    while True:
        opc = input("Deseja realizar um saque?: ")
        if opc.lower() == "sim":
            conta_procurar = input("Digite o nome da conta para saque: ")
            for conta in lista_contas:

                if conta["nome"] == conta_procurar:
                    valor = float(input("Digite o valor do saque: "))
                    if conta["saldo"] >= valor:
                        
                        conta["saldo"] -= valor
                        print(f"Saque de {valor} realizado com sucesso na conta {conta['nome']}! \nSaldo atual: {conta['saldo']}")
                    else:
                        print(f"Saldo insuficiente para realizar o saque. Saldo atual: {conta['saldo']}")
                    break
                else:
                    print(f"Usuário {conta_procurar} não encontrado.")
        else:
            print("Operação cancelada.")
            break

def procurar_conta(nome):
    while True:
        
        opc = input("Deseja procurar uma conta?: ")
        if opc.lower() == "sim":
            conta_procurar = input("Digite o nome da conta para procurar: ")
            for conta in lista_contas:

                if conta["nome"] == conta_procurar:
                    print(f"Conta encontrada! Nome: {conta['nome']}, Idade: {conta['idade']}, Saldo: {conta['saldo']}")
                    break

                else:
                    print(f"Usuário {conta_procurar} não encontrado.")
        else:
            print("Operação de procura cancelada.")
            break

def listar_contas(nome, idade, saldo):
    while True:
        opc = input("Deseja listar as contas?: ")
        if opc.lower() == "sim":
            for conta in lista_contas:
                print(f"Nome: {conta['nome']}, Idade: {conta['idade']}, Saldo: {conta['saldo']}")
        else:
            print("Operação de listagem cancelada.")
            break