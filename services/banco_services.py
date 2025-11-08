from app.deposito import Deposito
from app.saque import Saque
from services.persistencia import Persistencia

class BancoServices:
    def __init__(self):
        self.clientes = Persistencia.carregar()

    def salvar(self):
        Persistencia.salvar(self.clientes)

    def listar_clientes(self):
        for cliente in self.clientes:
            print(f"Cliente: {cliente.nome}")

    def criar_cliente(self, cliente):
        self.clientes.append(cliente)
        self.salvar()

    def buscar_cliente_por_cpf(self, cpf):
        for cliente in self.clientes:
            if getattr(cliente, 'cpf', None) == cpf:
                return cliente
        return None
    
    def realizar_deposito(self, conta_numero, valor):
        transacao = Deposito(valor)
        conta_numero.cliente.realizar_transacao(conta_numero, transacao)
        self.salvar()

    def realizar_saque(self, conta_numero, valor):
        transacao = Saque(valor)
        conta_numero.cliente.realizar_transacao(conta_numero, transacao)
        self.salvar()    
