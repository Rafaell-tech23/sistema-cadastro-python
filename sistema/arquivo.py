from sistema.interface import cabecalho, leia_int

def arquivo_existe(nome):
    try:
        with open(nome, 'rt', encoding='utf-8'):
            return True
    except FileNotFoundError:
        return False

def criar_arquivo(nome):
    try:
        with open(nome, 'wt+', encoding='utf-8'):
            print(f'Arquivo {nome} criado com sucesso!')
    except Exception as erro:
        print(f'Houve um erro na criação do arquivo: {erro}')

def ler_arquivo(nome):
    try:
        with open(nome, 'rt', encoding='utf-8') as arquivo:
            cabecalho('PESSOAS CADASTRADAS')
            for linha in arquivo:
                dado = linha.strip().split(';')
                if len(dado) == 2:
                    print(f'{dado[0]:<30}{dado[1]:>3} anos')
    except FileNotFoundError:
        print('Erro ao ler o arquivo: arquivo não encontrado.')
    except Exception as erro:
        print(f'Erro ao ler o arquivo: {erro}')

def cadastrar(arq, nome='desconhecido', idade=0):
    try:
        with open(arq, 'at', encoding='utf-8') as arquivo:
            arquivo.write(f'{nome};{idade}\n')
            print(f'Novo registro de {nome} adicionado.')
    except Exception as erro:
        print(f'Houve um erro na hora de escrever os dados: {erro}')

def apagar_pessoa(nome_arq):
    try:
        with open(nome_arq, 'rt', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()

        if not linhas:
            print('Nenhuma pessoa cadastrada para apagar. ')
            return 

        cabecalho('APAGAR PESSOA')
        for i, linha in enumerate (linhas, start=1):
            dado = linha.strip().split(';')
            if len(dado) == 2:
                print(f'\033[33m{i}\033[m - {dado[0]:<30}{dado[1]:>3} anos')

        print('\033[33m0\033[m - Cancelar')
        indice = leia_int('\nDigite o número da pessoa para apagar: ')

        if indice == 0:
            print('Operação Cancelada')
            return

        if 1 <= indice <= len(linhas):
            removida = linhas.pop(indice - 1)
            nome_removido = removida.strip().split(';')[0]
            with open(nome_arq, 'wt', encoding='utf-8') as arquivo:
                arquivo.writelines(linhas)
            print(f'\033[32mRegistro de {nome_removido} removido com sucesso!\033[m')
        else:
            print('\033[31mERRO: número fora da lista.\033[m')
    
    except Exception as erro:
        print(f'\033[31mErro ao apagar registro: {erro}\033[m')

