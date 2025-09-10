import re
from datetime import datetime
import uuid

# Base de dados simulada
alunos = {}

# Validações
def validar_nome(nome):
    return nome.strip() != ""

def validar_email(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email)

def validar_data(data):
    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False

# Geração de matrícula única
def gerar_matricula():
    return str(uuid.uuid4())[:8]

# Cadastro
def cadastrar_aluno():
    print("\nCadastro de Aluno")
    nome = input("Nome: ").strip()
    email = input("E-mail: ").strip()
    nascimento = input("Data de nascimento (dd/mm/aaaa): ").strip()

    if not validar_nome(nome):
        print("Nome inválido")
        return
    if not validar_email(email):
        print("E-mail inválido")
        return
    if not validar_data(nascimento):
        print("Data de nascimento inválida")
        return

    matricula = gerar_matricula()
    alunos[matricula] = {
        "matricula": matricula,
        "nome": nome,
        "email": email,
        "nascimento": nascimento
    }
    print(f"Aluno cadastrado com sucesso. Matrícula: {matricula}")

# Atualização
def atualizar_aluno():
    print("\nAtualizar Aluno")
    matricula = input("Digite a matrícula: ").strip()
    aluno = alunos.get(matricula)

    if not aluno:
        print("Matrícula não encontrada")
        return

    print("Deixe em branco para manter o valor atual")
    nome = input(f"Novo nome ({aluno['nome']}): ").strip()
    email = input(f"Novo e-mail ({aluno['email']}): ").strip()
    nascimento = input(f"Nova data de nascimento ({aluno['nascimento']}): ").strip()

    if nome and validar_nome(nome):
        aluno["nome"] = nome
    if email and validar_email(email):
        aluno["email"] = email
    if nascimento and validar_data(nascimento):
        aluno["nascimento"] = nascimento

    print("Dados atualizados com sucesso")

# Exclusão
def excluir_aluno():
    print("\nExcluir Aluno")
    matricula = input("Digite a matrícula: ").strip()
    if matricula in alunos:
        del alunos[matricula]
        print("Aluno removido com sucesso")
    else:
        print("Matrícula não encontrada")

# Consulta individual
def consultar_aluno():
    print("\nConsultar Aluno")
    matricula = input("Digite a matrícula: ").strip()
    aluno = alunos.get(matricula)
    if aluno:
        print("-" * 30)
        for chave, valor in aluno.items():
            print(f"{chave.capitalize()}: {valor}")
        print("-" * 30)
    else:
        print("Matrícula não encontrada")

# Listagem
def listar_alunos():
    print("\nLista de Alunos")
    if not alunos:
        print("Nenhum aluno cadastrado")
        return
    for aluno in alunos.values():
        print("-" * 30)
        for chave, valor in aluno.items():
            print(f"{chave.capitalize()}: {valor}")
        print("-" * 30)

# Menu principal
def menu():
    while True:
        print("\nMenu")
        print("1 - Cadastrar aluno")
        print("2 - Atualizar aluno")
        print("3 - Excluir aluno")
        print("4 - Listar todos os alunos")
        print("5 - Consultar aluno por matrícula")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            atualizar_aluno()
        elif opcao == "3":
            excluir_aluno()
        elif opcao == "4":
            listar_alunos()
        elif opcao == "5":
            consultar_aluno()
        elif opcao == "0":
            print("Encerrando o sistema")
            break
        else:
            print("Opção inválida")

# Executa o menu
menu()