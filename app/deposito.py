from app.transacao import Transacao
from datetime import datetime

class Deposito(Transacao):
    def __init__(self, valor):
        self.valor = valor
        self.data = datetime.now()

    def registrar(self, conta):
        conta.saldo += self.valor
        conta.historico.adicionar_transacao(self)
        return True
    
    def __str__(self):
        data_fomatada = self.data.strftime("%d/%m/%Y %H:%M:%S")
        return f"[{data_fomatada}] | Depósito de R$ {self.valor:.2f} realizado com sucesso!."