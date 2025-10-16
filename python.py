import time

usuarios = [("Beni", "123456"), ("Manu", "242113"), ("Davi", "676767")]
tentativas = 0
logado = False

while logado == False:
    print("Login")

    if tentativas == 3:
        print("Limite atingido!")
        time.sleep(5)
        tentativas = 0
        print("Tente novamente!")

    usuario = input("Digite o usuário: ")
    usuarioEncontrado = False
    for usuarioCorreto, senhaCorreta in usuarios:
        if usuario == usuarioCorreto:
            usuarioEncontrado = True
            senha = input("Digite a senha: ")
            if senha == senhaCorreta:
                print("Login realizado com sucesso!")
                logado = True
                break
            else:
                print("Senha inválida.")
                tentativas += 1
    if usuarioEncontrado == False:
        print(f"Usuário '{usuario}' não encontrado.")
        tentativas += 1

    if logado:
        break

while logado:
    print("1- Mostrar Perfil \n 2- Criar usuário \n 3- Sair")
    opcao = int(input("Digite a opção: "))

    if opcao == 1:
        print(f"Usuário: '{usuario}'")
    elif opcao == 2:
        print("Criar Novo Usuário")
        usuarioNovo = input("Digite o nome do novo usuário: ")
        senhaNovo = input("Digite a nova senha: ")
        usuarios.append((usuarioNovo, senhaNovo))
        print(f"{usuarios}")
    elif opcao == 3:
        print("Saindo..")
        logado = False
        break
    else:
        print("Opção inválida")
