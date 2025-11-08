from app.historico import Historico
from app.deposito import Deposito
from app.saque import Saque


class Conta:
    def __init__(self, numero_conta, cliente, agencia="0001"):
        self.saldo = 0.0
        self.agencia = agencia
        self.numero_conta = numero_conta
        self.cliente = cliente
        self.historico = Historico()

    def saldo_atual(self):
        return self.saldo

    def depositar(self, valor):
        if valor <= 0:
            print("Operação falhou! O valor do depósito deve ser positivo.")
            return False

        transacao = Deposito(valor)
        transacao.registrar(self)
        return True
    
    def sacar(self, valor):
        if valor <= 0:
            print("Saque não realizado! O valor do saque deve ser positivo.")
            return False
        
        transacao = Saque(valor)
        sucesso = transacao.registrar(self)

        if not sucesso:
            print("Saque não realizado! Saldo insuficiente.")
            return False
        
        return True