alunos_lista = []

def alunos(nome, idade, nota):
    while True:
        opcao = input("Deseja adicionar um aluno?: ")

        if opcao == "s":
            nome = input("Digite o nome do aluno: ")
            idade = int(input("Digite a idade do aluno: "))
            n1 = float(input("Digite a primeira nota: "))
            n2 = float(input("Digite a segunda nota: "))
            n3 = float(input("Digite a terceira nota: "))

            nota = (n1+n2+n3)/3

            aluno = {
            "nome": nome,
            "idade": idade,
            "nota": nota
            }

            alunos_lista.append(aluno)
            print(alunos_lista)
        
        else:
            print("Falha ao adicionar aluno.")
            break

def remover_aluno(nome, idade, nota):
    while True:
            opcao = input("Deseja remover um aluno?: ")

            if opcao == "s":
                aluno_remover = input("Digite o nome do aluno que deseja remover: ")
                for aluno in alunos_lista:

                    if aluno_remover == aluno["nome"]:
                        alunos_lista.remove(aluno)
                        print(f"Aluno {aluno_remover} removido com sucesso.")
                        break
                    else:
                        print(f"Aluno {aluno_remover} não encontrado.")
                        
            else:
                print("Falha ao remover aluno.")
                break

def procurar_aluno(nome, idade, nota):
    while True:
        opcao = input("Deseja procurar um aluno?: ")

        if opcao == "s":
            aluno_procurar = input("Digite o nome do aluno que deseja procurar: ")
            for aluno in alunos_lista:

                if aluno_procurar == aluno["nome"]:
                    print(alunos_lista[alunos_lista.index(aluno)])
                    break
                else:
                    print(f"Aluno {aluno_procurar} não encontrado.")
                    break
        else:
            print("Falha ao procurar aluno.")
            break

def calcular_media_alunos(nome, idade, nota):
    while True:
        opcao = input("Deseja calcular a média dos alunos?: ")

        if opcao == "s":
            if len(alunos_lista) > 0:
                media = sum(aluno["nota"] for aluno in alunos_lista) / len(alunos_lista)
                print(f"A média das notas dos alunos é: {media:.2f}")
            
            else:
                print("Não há alunos na lista para calcular a média.")
        else:
            print("Falha ao calcular a média dos alunos.")
            break

def listar_alunos(nome, idade, nota):
    while True: 
        opcao = input("Deseja listar todos os alunos?: ")

        if opcao == "s":
            if len(alunos_lista) > 0:
                print("Lista de alunos:")
                for aluno in alunos_lista:
                    print(f"Nome: {aluno['nome']}, Idade: {aluno['idade']}, Nota: {aluno['nota']:.2f}")
            else:
                print("Não há alunos na lista para exibir.")
        else:
            print("Falha ao listar os alunos.")
            break

alunos("nome", "idade", "nota")  
remover_aluno("nome", "idade", "nota")
procurar_aluno("nome", "idade", "nota")
calcular_media_alunos("nome", "idade", "nota")    
listar_alunos("nome", "idade", "nota")  