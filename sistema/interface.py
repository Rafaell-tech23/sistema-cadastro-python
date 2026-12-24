def linha(tam=42):
    return '-' * tam

def cabecalho(txt):
    print(linha())
    print(txt.center(42))
    print(linha())

def leia_int(msg):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mERRO: por favor, digite um número inteiro válido.\033[m')
            continue
        except KeyboardInterrupt:
            print('\n\033[31mUsuário preferiu não digitar esse número. \033[m')
            return 0
        else:
            return n

def menu(lista):
    cabecalho('MENU PRINCIPAL')  
    for i, item in enumerate(lista, start=1):
        print(f'\033[33m{i}\033[m - \033[34m{item}\033[m')
    print(linha()) 
    opcao = leia_int('\033[32mSua opção: \033[m')
    return opcao     
        
            

