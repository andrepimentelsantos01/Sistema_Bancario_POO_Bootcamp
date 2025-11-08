class Cliente:
    def __init__(self, endereco, telefone):
        self.endereco = endereco
        self.telefone = telefone
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        if conta not in self.contas:
            print("Esta conta não pertence ao cliente.")
            return False
        
        transacao.registrar(conta)
        return True

    def adicionar_conta(self, conta):
        self.contas.append(conta)    