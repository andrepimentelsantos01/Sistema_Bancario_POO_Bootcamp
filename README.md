Classe Historico

Atributos:

- transacoes : list<Transacao>

Métodos:

+ adicionar_transacao(transacao : Transacao) : None

Interface Transacao

Métodos:

+ registrar(conta : Conta) : None

Classe Deposito

Herda de: Transacao

Atributos:

- valor : float

Classe Saque

Herda de: Transacao

Atributos:

- valor : float

Classe Conta

Atributos:

- saldo : float

- numero : int

- agencia : str

- cliente : Cliente

- historico : Historico

Métodos:

+ saldo() : float

+ nova_conta(cliente : Cliente, numero : int) : Conta

+ sacar(valor : float) : bool

+ depositar(valor : float) : bool

Classe ContaCorrente

Herda de: Conta

Atributos:

- limite : float

- limite_saques : int

Classe Cliente

Atributos:

- endereco : str

- contas : list<Conta>

Métodos:

+ realizar_transacao(conta : Conta, transacao : Transacao) : None

+ adicionar_conta(conta : Conta) : None

Classe PessoaFisica

Herda de: Cliente

Atributos:

- cpf : str

- nome : str

- data_nascimento : date

Relacionamentos

Cliente 1 — * Conta → um cliente pode ter várias contas.

Conta 1 — 1 Historico → cada conta tem um histórico.

Historico 1 — * Transacao → o histórico guarda várias transações.

Cliente realiza Transacao (relação de uso).

ContaCorrente e PessoaFisica são subclasses de Conta e Cliente, respectivamente.