from time import sleep
from sistema.interface import cabecalho, leia_int, menu
from sistema.arquivo import arquivo_existe, criar_arquivo, ler_arquivo, cadastrar, apagar_pessoa

ARQ = 'dados.txt'

if not arquivo_existe(ARQ):
    criar_arquivo(ARQ)

while True:
    resposta = menu([
        'Ver pessoas cadastradas',
        'Cadastrar nova pessoa',
        'Apagar pessoa',
        'Sair do Sistema'
    ])

    if resposta == 1:
        ler_arquivo(ARQ)
    elif resposta == 2:
        cabecalho('NOVO CADASTRO')
        nome = str(input('Nome: ')).strip()
        idade = leia_int('Idade: ')
        cadastrar(ARQ, nome, idade)
    elif resposta == 3:
        apagar_pessoa(ARQ)
    elif resposta == 4:
        cabecalho('Saindo do sistema... Até logo!')
        break
    else:
        print('\033[31mERRO! Digite uma opção válida!\033[m')
        sleep(2)
