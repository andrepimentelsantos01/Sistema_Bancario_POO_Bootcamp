from app.cliente import Cliente

class PessoaFisica(Cliente):
    def __init__(self, nome, cpf, data_nascimento, endereco, telefone):
        super().__init__(endereco, telefone)
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento

    def __str__(self):
        return f"PessoaFisica(nome={self.nome}, cpf={self.cpf})"