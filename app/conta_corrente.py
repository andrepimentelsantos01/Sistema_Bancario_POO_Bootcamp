from app.conta import Conta
from app.saque import Saque

class ContaCorrente(Conta, Saque):
    def __init__(self, numero_conta, cliente, limite=500, limite_saques=3):
        super().__init__(numero_conta, cliente)
        self.limite = limite
        self.limite_saques = limite_saques
        self.saques_realizados = 0

    def sacar(self, valor):
        if self.saques_realizados >= self.limite_saques:
            print("Limite de saques diários atingido.")
            return False
        
        if valor > (self.saldo + self.limite):
            print("Saque não permitido: ultrapassa o limite da conta!")
            return False
        
        if super().sacar(valor):
            self.saques_realizados += 1
            return True
        
        return False
    
    def __str__(self):
        return f"Conta Corrente - Número: {self.numero_conta} - Cliente: {self.cliente.nome} - Saldo: R$ {self.saldo:.2f} - Limite: R$ {self.limite:.2f}"