criar_conta = str(input("Olá, você deseja criar uma conta no banco?"))
contas = {}
while criar_conta == "sim":
    nome = (input("Digite seu nome:\n"))
    senha = (input("Digite sua senha:\n"))
    contas[nome] = {
        "senha": senha,
        "saldo": 0
    
    }
    break
def menu():
    print("1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Transferir")
    print("4 - Sair")
def ver_saldo(contas[nome]["saldo"]):
    print(f"Seu saldo é: {contas[nome]["saldo"]}\n")
def dep(saldo):

try:
    entrar_banco = str(input("Você deseja fazer login?(sim/não)\n"))
except: print("Algo de errado aconteceu, tente novamente.\n")
if entrar_banco == "sim":
    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")
    if nome in contas and contas[nome]["senha"] == senha:
        print("Login efetuado com sucesso!")
    else:
        print("Nome ou senha errados.")
while entrar_banco == "sim" and nome in contas and contas[nome]["senha"] == senha:
    menu()
    try:
        escolher_menu = str(input("Escolha um menu: \n"))
    except: print("Escreva os números exigidos.")
    match escolher_menu:
        case "1":
            ver_saldo(contas[nome]["saldo"])
        case "2":
            




