# 📌 Sistema de Cadastro de Pessoas (Python)

Sistema interativo via terminal desenvolvido em Python para cadastrar, listar e remover registros com persistência de dados em arquivo de texto (`.txt`).

Projetado com foco em boas práticas de programação, modularização e tratamento de exceções.

---

## 🚀 Funcionalidades

- **Menu Interativo:** Navegação simples via console para escolha de opções.
- **Listagem de Registros:** Leitura e exibição formatada dos dados armazenados.
- **Cadastro de Pessoas:** Inclusão de novos nomes e idades com validação de entradas.
- **Remoção de Registros:** Exclusão de pessoas cadastradas por número, com regravação automática do arquivo `.txt`.
- **Persistência de Dados:** Verificação automática da existência do arquivo `.txt` e criação do arquivo caso não exista.
- **Tratamento de Erros:** Validação de tipos de dados informados pelo usuário para prevenir falhas de execução (`try/except`).

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3
- **Conceitos:** Modularização de código, manipulação de arquivos no disco, tratamento de exceções e estruturas de controle.

---

## 📂 Estrutura do Projeto

```text
sistema-cadastro-python/
├── main.py                # Arquivo principal para execução do sistema
├── dados.txt              # Base de dados local em formato texto
└── sistema/               # Módulo do sistema
    ├── __init__.py
    ├── arquivo.py         # Funções para manipulação do arquivo .txt
    └── interface.py       # Funções de formatação de menus e validação de dados
```

---

## ⚙️ Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Rafaell-tech23/sistema-cadastro-python.git
   ```

2. **Acesse a pasta do projeto e execute:**
   ```bash
   cd sistema-cadastro-python
   python3 main.py
   ```

---

## 👨‍💻 Autor

Desenvolvido por **Carlos Rafael Gomes de Souza**  
Estudante de Engenharia da Computação  
[LinkedIn](https://www.linkedin.com/in/carlos-rafael-gomes-de-souza-5aa411362/) | [GitHub](https://github.com/Rafaell-tech23)
