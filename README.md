# 🏦 Desafio de Projeto: Sistema Bancário Otimizado (POO & Python)

Este projeto consiste na refatoração e otimização de um sistema bancário simples, utilizando **Python** para aplicar Programação Funcional e Fundamentos de POO através do gerenciamento eficiente de argumentos de função, classes e estruturas de dados (dicionários).

---

## ✨ Critérios de Otimização e Funcionalidades Implementadas

O principal objetivo foi **modularizar o código** e demonstrar o controle sobre a passagem de argumentos em Python.

### 1. Separação de Responsabilidades (Funções)

As operações básicas (`saque`, `deposito`, `extrato`) foram isoladas em funções dedicadas, conforme as regras de passagem de argumentos:

| Função | Tipo de Argumento | Regra de Negócio |
| :--- | :--- | :--- |
| `saque` | **Apenas Nomeado** (`*`) | Utiliza argumentos nomeados para garantir a clareza e legibilidade da chamada. |
| `deposito` | **Apenas Posicional** (`/`) | Força a passagem dos argumentos na ordem correta, priorizando a segurança e a performance. |
| `extrato` | **Posicional e Nomeado** (`/, *`) | Recebe o saldo por posição e o extrato por nome. |

### 2. Cadastro de Usuários e Contas (Gerenciamento de Dados)

Foram implementadas as funções de cadastro para gerenciar entidades do sistema, utilizando **dicionários** como estrutura de dados:

| Função | Estrutura de Dados | Regras de Negócio |
| :--- | :--- | :--- |
| `criar_usuario` | **Dicionário** | Validação de CPF único (não permite duplicidade) e armazenamento de dados padronizados. |
| `criar_conta` | **Dicionário** | Agência fixa (`0001`) e número da conta sequencial. Relação **1 para N** (1 usuário pode ter N contas). |

---

## 🛠️ Habilidades Técnicas Demonstradas

* **Gerenciamento de Argumentos:** Aplicação prática dos argumentos **posicionais (`/`)** e **nomeados (`*`)** para criar APIs de função robustas e seguras.
* **Programação Funcional:** Utilização de funções isoladas que manipulam o estado do sistema (retornando novos valores de `saldo` e `extrato`).
* **Estruturas de Dados:** Uso eficiente de **dicionários** para simular o banco de dados e gerenciar as relações entre usuários e suas contas.

---

## 🚀 Como Executar o Projeto

1.  Clone o repositório:
    ```bash
    git clone [https://github.com/RDev-Tech/Desafio-de-projeto-trilha-python-dio-RD.git](https://github.com/RDev-Tech/Desafio-de-projeto-trilha-python-dio-RD.git)
    ```
2.  Navegue até o diretório e execute o arquivo principal (`desafio.py`):
    ```bash
    cd Desafio-de-projeto-trilha-python-dio-RD
    python desafio.py
    ```

O programa iniciará um menu interativo para simular as operações bancárias.
