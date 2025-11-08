from app.transacao import Transacao
from datetime import datetime

class Saque(Transacao):
    def __init__(self, valor):
        self.valor = valor
        self.data = datetime.now()

    def registrar(self, conta):
        if conta.saldo >= self.valor:
            conta.saldo -= self.valor
            conta.historico.adicionar_transacao(self)
            return True
        else:
            conta.historico.adicionar_transacao(self)
            return False

    def __str__(self):
        data_formatada = self.data.strftime("%d/%m/%Y %H:%M:%S")
        return f"[{data_formatada}] | Saque de R$ {self.valor:.2f} realizado com sucesso!."