import os

restaurantes = []


def exibir_nome_do_programa():
    '''Essa Função é para exibir o nome do programa'''
    print('Olá! Seja bem-vindo ao 𝔻𝕖𝕝𝕚𝕔𝕚𝕠𝕤\n')


def exibir_opções():
    '''Essa Função é para exibir as opções do menu'''
    print("1- Cadastrar restaurante")
    print("2- Listar restaurantes")
    print("3- Alternar estado do restaurante")
    print("4- Sair\n")


def Encerrando_programa():
    '''Essa Função é para encerrar o programa'''
    exibir_subtitulo('Saindo...')


def opcao_invalida():
    '''Essa Função é para tratar opções inválidas digitadas pelo usuário'''
    print('Opção inválida!')
    voltar_ao_menu_principal()


def voltar_ao_menu_principal():
    '''Essa Função é para solicitar uma tecla antes de retornar ao menu principal'''
    input('\nDigite qualquer tecla para voltar ao menu: ')
    main()


def exibir_subtitulo(texto):
    '''Essa Função é para limpar a tela e exibir o cabeçalho das seções'''
    os.system('cls' if os.name == 'nt' else 'clear')
    linha = '-' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_novo_restaurante():
    '''Essa Função é para cadastrar restaurante'''
    exibir_subtitulo('Cadastrando novo restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante: ')
    categoria = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_do_restaurante)
    print(f'\nO restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    voltar_ao_menu_principal()


def listar_restaurantes():
    '''Essa Função é para listar os restaurantes cadastrados'''
    exibir_subtitulo('Listando restaurantes')

    if not restaurantes:
        print('Nenhum restaurante cadastrado.')
    else:
        for restaurante in restaurantes:
            nome_restaurante = restaurante['nome']
            categoria = restaurante['categoria']
            ativo = 'ativado' if restaurante['ativo'] else 'desativado'
            print(f' - {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_ao_menu_principal()


def alternar_estado_restaurante():
    '''Essa Função é para alternar o estado (ativo/inativo) de um restaurante'''
    exibir_subtitulo('Alterando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso!' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso!'
            print(f'\n{mensagem}')

    if not restaurante_encontrado:
        print("\nO restaurante não foi encontrado.")

    voltar_ao_menu_principal()


def escolher_opções():
    '''Essa Função é para capturar e direcionar a opção escolhida pelo usuário'''
    try:
        opcao_escolhida = int(input("Digite a opção desejada: "))
        print(f'Você escolheu a opção: {opcao_escolhida}\n')

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            Encerrando_programa()
        else:
            opcao_invalida()
    except ValueError:
        opcao_invalida()


def main():
    '''Essa Função é o ponto de entrada principal do programa'''
    os.system('cls' if os.name == 'nt' else 'clear')
    exibir_nome_do_programa()
    exibir_opções()
    escolher_opções()


if __name__ == '__main__':
    main()