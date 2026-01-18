import json
import os

# Caminho do arquivo JSON (sempre na mesma pasta do app.py)
CAMINHO_ARQUIVO = os.path.join(os.path.dirname(__file__), 'pessoas.json')

# Lista principal
pessoas = []


# ---------- FUNÇÕES DE ARQUIVO ----------
def carregar_dados():
    global pessoas
    if os.path.exists(CAMINHO_ARQUIVO):
        try:
            with open(CAMINHO_ARQUIVO, 'r') as arquivo:
                pessoas = json.load(arquivo)
        except json.JSONDecodeError:
            pessoas = []
    else:
        pessoas = []


def salvar_dados():
    with open(CAMINHO_ARQUIVO, 'w') as arquivo:
        json.dump(pessoas, arquivo, indent=4)


# ---------- FUNÇÕES DO SISTEMA ----------
def cadastrar_pessoa():
    nome = input('Nome: ')
    idade = input('Idade: ')

    pessoa = {
        'nome': nome,
        'idade': idade
    }

    pessoas.append(pessoa)
    salvar_dados()
    print('Pessoa cadastrada com sucesso!')


def listar_pessoas():
    if not pessoas:
        print('Nenhuma pessoa cadastrada.')
    else:
        print('\nPESSOAS CADASTRADAS:')
        for i, pessoa in enumerate(pessoas, start=1):
            print(f"{i} - {pessoa['nome']} ({pessoa['idade']} anos)")


def menu():
    print('\n--- MENU ---')
    print('1 - Cadastrar pessoa')
    print('2 - Listar pessoas')
    print('3 - Sair')


def main():
    carregar_dados()

    opcao = ''
    while opcao != '3':
        menu()
        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            cadastrar_pessoa()
        elif opcao == '2':
            listar_pessoas()
        elif opcao == '3':
            print('Saindo do sistema...')
        else:
            print('Opção inválida. Tente novamente.')



main()



