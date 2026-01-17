# --- FUNÇÃO DO MENU ---
print('projeto cadastro python')


def menu():
    print('\n --- MENU---')
    print('1 - Cadastrar pessoa')
    print('2 -  Listar pessoas')
    print('3 - Sair')


opcao = ''
while opcao != '3':
    menu()
    opcao = input(' escolha uma opcao: ')
    if opcao == '1':
        print('voce escolheu Cadastrar pessoa')
    elif opcao == '2':
        print('voce escolheu Listar pessoas')
    elif opcao == '3':
        print('saindo do sistema')
    else:
        print('Opcao invalida tente novamente')
