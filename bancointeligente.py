criar_conta = str(input("Olá, você deseja criar uma conta no banco?"))
import json
import os 
if not os.path.exists("dados"):
    os.makedirs("dados")
def salvar (contas):
    with open("dados/contas.json", "w") as arquivo:

        json.dump(contas, arquivo)
def carregar():
    try:
        with open("dados/contas.json", "r") as arquivo:

            return json.load(arquivo)
    except:
            return {}

contas = carregar()
while criar_conta == "sim":
    nome = (input("Digite seu nome:\n"))
    senha = (input("Digite sua senha:\n"))
    contas[nome] = {
        "senha": senha,
        "saldo": 0
    }
    salvar(contas)
    break

def menu():
    print("1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Transferir")
    print("4 - Sair")
def ver_saldo(contas, nome):
    print(f"Seu saldo é: {contas[nome]["saldo"]}\n")
def add_saldo(contas, nome):
    deps = float(input("quanto você quer depositar?\n"))
    contas[nome]["saldo"] = contas[nome]["saldo"] + deps
    print(f"Saldo depositado com sucesso!\n")
    salvar(contas)
def transferir_saldo(contas, nome, destino, valor):
    if destino in contas:
        if valor > 0:
            if contas[nome]["saldo"] >= valor:
                contas[nome]["saldo"] -= valor; 
                contas[destino]["saldo"] += valor; 
                print("Transferência realizada com sucesso!\n")
            else:
                print("Saldo insuficiente\n")
        else: 
            print("Valor inválido! \n")
    else: 
        print("Essa conta não existe.\n")
    salvar(contas)


try:
    entrar_banco = str(input("Você deseja fazer login?(sim/não)\n"))
except: print("Algo de errado aconteceu, tente novamente.\n")
if entrar_banco == "sim":
    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")
    if nome in contas and contas[nome]["senha"] == senha:
        print("Login efetuado com sucesso!\n")
    else:
        print("Nome ou senha errados.")
while entrar_banco == "sim" and nome in contas and contas[nome]["senha"] == senha:
    menu()
    try:
        escolher_menu = str(input("Escolha um menu: \n"))
    except: print("Escreva os números exigidos.\n")
    match escolher_menu:
        case "1":
            ver_saldo(contas, nome)
        case "2":
            add_saldo(contas, nome)
        case "3":
             valor = float(input("Quanto você quer transferir?\n"))
             destino = input("Para quem você deseja transferir?\n")
             transferir_saldo(contas, nome, destino, valor)
        case "4":
            break
            




