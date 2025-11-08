from datetime import date
from app.pessoa_fisica import PessoaFisica
from app.conta_corrente import ContaCorrente
from app.deposito import Deposito
from app.saque import Saque

# Criando cliente
cliente_pf = PessoaFisica("João da Silva", "123.456.789-00", date(1990, 5, 20), "Rua das Flores, 123", "(11) 91234-5678")

# Criando conta corrente
conta_corrente = ContaCorrente(numero_conta=3001, cliente=cliente_pf, limite=500, limite_saques=2)
cliente_pf.adicionar_conta(conta_corrente)

# Realizando operações
cliente_pf.realizar_transacao(conta_corrente, Deposito(1000))
cliente_pf.realizar_transacao(conta_corrente, Saque(400))
cliente_pf.realizar_transacao(conta_corrente, Saque(700))  # dentro do limite
cliente_pf.realizar_transacao(conta_corrente, Saque(100))  # deve falhar (limite de saques)

# Exibindo extrato
print(f"\nSaldo final: R$ {conta_corrente.saldo_atual():.2f}")
print("Histórico de transações:")
for transacao in conta_corrente.historico.transacoes:
    print("-", transacao)