def menu_principal():
    menu_principal = """
========BEM VINDO!========
 
[c] Crie seu usuário
[l] Listar usuários
[a] Acessar usuário
[q] Sair
                  
==========================

>>>"""
    
    return input(menu_principal)

def menu_usuario():
    menu_do_usuario = """
==========================

[l] Listar contas
[a] Adicionar nova conta
[d] Depositar
[s] Sacar
[e] Exibir extrato
[i] Inativar conta
[c] Cancelar conta
[q] Sair da conta

==========================

>>>"""
    return input(menu_do_usuario)

def criar_usuario(usuarios):
    cpf = input('Informe o número do seu CPF (Somente números): ')
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print('Já existe um usuário com esse CPF!')
        return
    
    nome = input('Informe seu nome completo: ')
    data_de_nascimento = input('Informe sua data de nascimento (dd-mm-aaaa): ')
    endereco = input('Informe o seu endereço (logradouro, nro - bairro - cidade/estado): ')

    usuarios.append({'nome': nome, 'data_de_nascimento': data_de_nascimento, 'cpf': cpf, 'endereco': endereco})

    print('Usuário criado com sucesso!')

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input('informe o número do CPF do usuário: ')
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print('Conta criada com sucesso!')
        return {'agencia': agencia, 'numero_conta': numero_conta, 'usuario': usuario, 'status': 'Ativa'}
    
    print('O Usuário não foi encontrado, fluxo de criação de conta encerrado!')

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario['cpf'] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def listar_contas(contas):
    for conta in contas:
        linha = f'''
Agência: {conta['agencia']}
Conta: {conta['numero_conta']}
Status: {conta['status']}
Titular: {conta['usuario']['nome']}
'''
        
    print(linha)

def listar_usuarios(usuarios):
    for usuario in usuarios:
        linha = f'Usuário: {usuario['nome']}'
        
        print(linha)

def deposito(saldo, valor, extrato,/):   
    if valor > 0: 
      saldo += valor
      extrato += f'Deposito no valor de: R$ {valor}'
      print(f'O valor de: R${valor} foi depositado em sua conta!')
    else:
        print('Não foi possível realizar a operação, o saldo informado é inválido, gentileza informar um valor a cima de R$0.')

    return saldo, extrato

def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = saldo > valor
    excedeu_limite = valor > limite
    excedeu_qtd_saque = numero_saques >= limite_saques

    if excedeu_saldo:
        print(f'Não foi possível concluir a operação, você não possui saldo suficiente.')

    elif excedeu_limite:
        print(f'Não foi possível concluir a operação, o valor que deseja sacar excede o limite por operação.')

    elif excedeu_qtd_saque:
        print(f'Não foi possível concluir a operação, você atingiu o limite de saque diário.')

    elif valor > 0:
        saldo -= valor
        extrato += f'Saque no valor de: R$ {valor}'
        numero_saques += 1
        print(f'Operação realizada com sucesso! Retire as cédulas abaixo!')

    else:
        print('Não foi possível concluir a operação, valor informado é invalido, gentileza informar um valor a cima de R$0.')

    return saldo, extrato

def exibir_extrato(saldo, /, *,extrato):
    print('========EXTRATO========')
    print("Nenhuma movimentação foi realizada na conta." if not extrato else extrato)
    print(f'Saldo atual R$ {saldo:.2f}')
    print('=======================')

def main():
    LIMITE_SAQUES = 3
    AGENCIA = '0001'

    saldo = 0
    limite = 1000
    extrato = ''
    numero_saques = 0
    usuarios = []
    contas = []
    numero_conta = 1

    while True:
        opcao = menu_principal()

        if opcao == 'c':
            criar_usuario(usuarios)

        elif opcao == 'l':
            listar_usuarios(usuarios)

        elif opcao == 'a':
            cpf = input('informe o número do CPF do usuário: ')
            usuario = filtrar_usuario(cpf, usuarios)
            if usuario:
                while True:

                        opcao_usuario = menu_usuario()

                        if opcao_usuario == 'l':
                            listar_contas(contas)
                            
                        elif opcao_usuario == 'a':                   
                            conta = criar_conta(AGENCIA, numero_conta, usuarios)

                            if conta:
                                contas.append(conta)
                                numero_conta += 1
                        
                        elif opcao_usuario == 'd':
                            valor = float(input('Informe o valor do depósito R$: '))

                            saldo, extrato = deposito(saldo, valor, extrato)

                        elif opcao_usuario == 's':
                            print(f'O seu saldo atual é de: R${saldo}')
                            valor = float(input('Informe o valor do saque:'))

                            saldo, extrato = saque(
                                saldo = saldo,
                                valor = valor,
                                extrato = extrato,
                                limite = limite,
                                numero_saques = numero_saques,
                                limite_saques = LIMITE_SAQUES,
                            )
                        
                        elif opcao_usuario == 'e':
                            exibir_extrato(saldo, extrato = extrato)
                                               
                        elif opcao_usuario == 'q':
                            print('Saindo da conta...')
                            break
            else:
                print('Usuário não encontrado, crie um usuário!')
                
        elif opcao == 'q':
            print(f'Fechando sistema...')
            break

        else:
            print('Opção informada está inválida, tente novamente ou digite [q] para fachar o sistema.')


main()








