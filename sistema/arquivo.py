from sistema.interface import cabecalho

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
    


