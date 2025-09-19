alunos = []

def cadastrar_aluno():
    print("\n== Cadastro de aluno ==")
    nome = input("Nome: ")
    idade = input("Idade: ")
    curso = input("Curso: ")

    aluno = {
        "nome": nome,
        "idade": idade,
        "curso": curso
    }
    alunos.append(aluno)
    print(f"\nAluno {nome} cadastrado com sucesso!")    

def listar_alunos():
    print("\n== Lista de alunos ==")
    if not alunos:
        print("Nenhum aluno cadastrado.")
    else:
        for i, aluno in enumerate(alunos, start=1):
            print(f"{i}. Nome: {aluno['nome']}, Idade: {aluno['idade']}, Curso: {aluno['curso']}")
        print()

def pesquisar_aluno():
    print("\n== Pesquisar aluno ==")
    nome_pesquisa = input("Digite o nome do aluno: ").strip().lower()
    encontrados = [aluno for aluno in alunos if nome_pesquisa in aluno['nome'].lower()]
    
    if encontrados:
        for aluno in encontrados:
            print(f"Nome: {aluno['nome']}, Idade: {aluno['idade']}, Curso: {aluno['curso']}")
        print()
    else:
        print("Nenhum aluno encontrado.")

def menu():
    while True:
        print("\n== Sistema de alunos ==")
        print("1. Cadastrar aluno")
        print("2. Listar todos os alunos")
        print("3. Pesquisar aluno")
        print("4. Sair")

        opcao = input("Escolha uma opção: ").strip()
        match opcao:
            case "1":
                cadastrar_aluno()
            case "2":
                listar_alunos()
            case "3":
                pesquisar_aluno()
            case "4":
                print("Saindo do sistema...")
                break
            case _:
                print("Opção inválida, tente novamente.\n")

menu()
