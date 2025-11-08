from app.cliente import Cliente

class PessoaJuridica(Cliente):
    def __init__(self, razao_social, cnpj, data_fundacao, endereco, telefone, nome_fantasia=None):
        super().__init__(endereco, telefone)
        self.razao_social = razao_social
        self.cnpj = cnpj
        self.data_fundacao = data_fundacao
        self.nome_fantasia = nome_fantasia

    def __str__(self):
        return f"{self.razao_social} (CNPJ: {self.cnpj})"