import json
import os
from datetime import datetime, date
from app.pessoa_fisica import PessoaFisica
from app.pessoa_juridica import PessoaJuridica
from app.conta import Conta
from app.conta_corrente import ContaCorrente

CAMINHO_DADOS = 'dados_banco.json'

class Persistencia:
    @staticmethod
    def salvar(clientes):
        dados = []
        for cliente in clientes:
            contas_serializadas = []
            for conta in cliente.contas:
                contas_serializadas.append({
                    'numero': conta.numero_conta,
                    'saldo': conta.saldo,
                    'tipo': conta.__class__.__name__,
                    'limite': getattr(conta, 'limite', None),
                    'limite_saque': getattr(conta, 'limite_saque', None),
                    'historico': [str(t) for t in conta.historico.transacoes],
                })
            dados.append({
                'tipo': cliente.__class__.__name__,
                'nome': getattr(cliente, 'nome', None),
                'cpf': getattr(cliente, 'cpf', None),
                'razao_social': getattr(cliente, 'razao_social', None),
                'cnpj': getattr(cliente, 'cnpj', None),
                'data_nascimento': getattr(cliente, 'data_nascimento', date(1900, 1, 1)).strftime('%Y-%m-%d'),
                'data_fundacao': getattr(cliente, 'data_fundacao', date(1900, 1, 1)).strftime('%Y-%m-%d'),
                'endereco': cliente.endereco,
                'telefone': cliente.telefone,
                'contas': contas_serializadas,
            })
        with open(CAMINHO_DADOS, 'w', encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)

    @staticmethod
    def carregar():
        if not os.path.exists(CAMINHO_DADOS):
            return []
        with open(CAMINHO_DADOS, 'r', encoding="utf-8") as f:
            dados = json.load(f)
        clientes = []
        for item in dados:
            if item['tipo'] == 'PessoaFisica':
                cliente = PessoaFisica(
                    nome=item['nome'],
                    cpf=item['cpf'],
                    data_nascimento=datetime.strptime(item['data_nascimento'], '%Y-%m-%d').date(),
                    endereco=item['endereco'],
                    telefone=item['telefone']
                )
            elif item['tipo'] == 'PessoaJuridica':
                cliente = PessoaJuridica(
                    razao_social=item['razao_social'],
                    cnpj=item['cnpj'],
                    data_fundacao=datetime.strptime(item['data_fundacao'], '%Y-%m-%d').date(),
                    endereco=item['endereco'],
                    telefone=item['telefone']
                )
            for conta_dados in item['contas']:
                if conta_dados['tipo'] == 'ContaCorrente':
                    conta = ContaCorrente(
                        numero_conta=conta_dados['numero'],
                        saldo=conta_dados['saldo'],
                        limite=conta_dados.get('limite', 0),
                        limite_saque=conta_dados.get('limite_saque', 0)
                    )
                else:
                    conta = Conta(
                        numero_conta=conta_dados['numero'],
                        saldo=conta_dados['saldo']
                    )
                for transacao_str in conta_dados['historico']:
                    conta.historico.adicionar_transacao(transacao_str)
                cliente.adicionar_conta(conta)
            clientes.append(cliente)
        return clientes    