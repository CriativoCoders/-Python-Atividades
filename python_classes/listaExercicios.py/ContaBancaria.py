# Minha classe vai ser conta bancaria
# coloquei o def para definir uma função que vai pertence a minha classe "Conta Bancaria".
# o init e um construtor em python ele vai ser automaticamente chamado quando um novo objeto da minha classe for criado
# exemplo : Titular, Numero_conta, saldo. esses são os novos objetos da minha classe.
# O self e um nome dado a um atributo, ou seja pode representar caracteristicas de algo ou alguem, na realização de um ato ou algo.

class contaBancaria:
    def __init__(self, Titular, numero_Conta, saldo=0):
        self.Titular = Titular
        self.numero_Conta = numero_Conta
        self.saldo = saldo

# aqui vou criar outra função chamada depositar onde vou adicionar o valor a ser depositado na conta

    def depositar(self, valor):
        self.saldo += valor
        return f"Saque no valor R$ {self.Valor} foi realizado. novo saldo R${self.saldo}"

    # O return informa que o saque foi realizado mostrando o novo saldo.
    # explicando o return de uma forma simples que pesquisei.
    # - imaginando que sou um Chef, e tenho uma receita que sigo para fazer um lanche, esse receitra pode-se considerar uma funçaõ em python
    # Quando eu sigo esta receita como fazer este lanche, eu faço determinadas tarefas especificas como misturar os ingredientes.
    # quando eu termino de fazer este lanche eu quero que alguem saiba que este lanche esta feito, para isso eu coloco o lanche no prato e sirvo a pessoa.
    # Isso e como o " return" e como eu servindo o lanche, e mostrando oque eu fiz. ou seja " Aqui esta o resultado do que fiz".

    # METODO PARA SACAR

    def sacar(self,Valor):
        if Valor > Valor:   # ( > ) vai verificar se o valor e suficiente para efetuar o saque.
            self.saldo -= Valor # Aqui se o saldo for sufiente ele vai subtrair o valor do saldo
            return f"O saque no valor de R$ {Valor} foi aprovado ! : saldo atual R${self.saldo} restantes" # aqui mostra que o saque foi aprovado, e retorna o saque atual.
        return "saldo insuficiente" # se o saldo não for suficinte o saque não vai ser aprovado.


    # FUNÇÃO PARA VER SALDO

    def Ver_Saldo(self):
        return f"saldo atual de {self.Titular}: R${self.saldo}"

conta = contaBancaria("Talita")
print(conta.depositar(100)) # valor do deposito 100 reais realizado, novo saldo: R$ 100 reais.
print(conta.sacar(30)) # depois que foi sacado 30 reais o saldo atual sera 70 reais :  self.saldo -= Valor
print(conta.ver_saldo()) # o meu saldo atual sera 70 reais


