from abc import ABC, abstractmethod

class Transacao(ABC):
    @abstractmethod
    def registrar(self, conta):
        if conta.saldo >= self.valor:
            conta.saldo -= self.valor
            conta.historico.adicionar_transacao(f"Saque de R$ {self.valor:.2f} realizado com sucesso!.")
            return True
        else:
            conta.historico.adicionar_transacao(f"Saque de R$ {self.valor:.2f} falhou. Saldo insuficiente.")
            return False