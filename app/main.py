from datetime import date, datetime
from app.pessoa_fisica import PessoaFisica
from app.pessoa_juridica import PessoaJuridica
from app.conta_corrente import ContaCorrente
from services.banco_services import BancoServices

def menu():
    banco=BancoServices()
    while True:
        print("\n🏦 === BANCO DIGITAL ===")
        print("1 — Cadastrar cliente")
        print("2 — Criar conta")
        print("3 — Depositar")
        print("4 — Sacar")
        print("5 — Listar clientes")
        print("6 — Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            nome = input("Nome: ")
            cpf = input("CPF: ")
            endereco = input("Endereço: ")
            telefone = input("Telefone: ")
            data_nascimento = input("Data de Nascimento (AAAA-MM-DD): ")
            cliente = PessoaFisica(
                nome,
                cpf,
                date.fromisoformat(data_nascimento),
                endereco,
                telefone
            )
            banco.criar_cliente(cliente)
            print("Cliente cadastrado com sucesso!")

        elif opcao == '2':
            cpf = input("CPF do cliente: ")
            cliente = banco.buscar_cliente_por_cpf(cpf)
            if not cliente:
                print("Cliente não encontrado.")
                continue
            numero_conta = input("Número da conta: ")
            conta = ContaCorrente(numero_conta, cliente)
            cliente.adicionar_conta(conta)
            banco.salvar()
            print("Conta criada com sucesso!")

        elif opcao == '3':
            cpf = input("CPF do cliente: ")
            cliente = banco.buscar_cliente_por_cpf(cpf)
            if not cliente:
                print("Cliente não encontrado.")
                continue
            valor = float(input("Valor do depósito: "))
            conta = cliente.contas[0]  # Supondo que o cliente tenha pelo menos uma conta
            banco.realizar_deposito(conta, valor)
            print("Depósito realizado com sucesso!")

        elif opcao == '4':
            cpf = input("CPF do cliente: ")
            cliente = banco.buscar_cliente_por_cpf(cpf)
            if not cliente:
                print("Cliente não encontrado.")
                continue
            valor = float(input("Valor do saque: "))
            conta = cliente.contas[0]  # Supondo que o cliente tenha pelo menos uma conta
            banco.realizar_saque(conta, valor)
            print("Saque realizado com sucesso!")

        elif opcao == '5':
            banco.listar_clientes()

        elif opcao == '6':
            print("Saindo do sistema. Até logo!")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()                   
