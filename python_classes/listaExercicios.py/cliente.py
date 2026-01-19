class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf


class ContaBancaria:
    def __init__(self, cliente, numero_conta):
        self.cliente = cliente
        self.numero_conta = numero_conta
        self.saldo = 0.0

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso na conta {self.numero_conta}.")
        else:
            print("Valor de depósito deve ser positivo.")

    def sacar(self, valor):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso na conta {self.numero_conta}.")
        else:
            print("Saque inválido. Verifique o valor e o saldo disponível.")

    def transferir(self, valor, conta_destino):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            conta_destino.depositar(valor)
            print(f"Transferência de R${valor:.2f} realizada da conta {self.numero_conta} para a conta {conta_destino.numero_conta}.")
        else:
            print("Transferência inválida. Verifique o valor e o saldo disponível.")

    def consultar_saldo(self):
        return self.saldo


class Banco:
    def __init__(self):
        self.clientes = {}
        self.contas = {}

    def cadastrar_cliente(self, nome, cpf):
        if cpf not in self.clientes:
            cliente = Cliente(nome, cpf)
            self.clientes[cpf] = cliente
            print(f"Cliente {nome} cadastrado com sucesso.")
        else:
            print("Cliente já cadastrado.")

    def abrir_conta(self, cpf, numero_conta):
        if cpf in self.clientes:
            if numero_conta not in self.contas:
                cliente = self.clientes[cpf]
                conta = ContaBancaria(cliente, numero_conta)
                self.contas[numero_conta] = conta
                print(f"Conta {numero_conta} aberta com sucesso para o cliente {cliente.nome}.")
            else:
                print("Número da conta já existe.")
        else:
            print("Cliente não encontrado.")

    def realizar_deposito(self, numero_conta, valor):
        if numero_conta in self.contas:
            self.contas[numero_conta].depositar(valor)
        else:
            print("Conta não encontrada.")

    def realizar_saque(self, numero_conta, valor):
        if numero_conta in self.contas:
            self.contas[numero_conta].sacar(valor)
        else:
            print("Conta não encontrada.")

    def realizar_transferencia(self, numero_conta_origem, numero_conta_destino, valor):
        if numero_conta_origem in self.contas and numero_conta_destino in self.contas:
            self.contas[numero_conta_origem].transferir(valor, self.contas[numero_conta_destino])
        else:
            print("Uma ou ambas as contas não foram encontradas.")

    def consultar_saldo(self, numero_conta):
        if numero_conta in self.contas:
            saldo = self.contas[numero_conta].consultar_saldo()
            print(f"Saldo da conta {numero_conta}: R${saldo:.2f}")
        else:
            print("Conta não encontrada.")


# Exemplo de uso
if __name__ == "__main__":
    banco = Banco()

    # Cadastrando clientes
    banco.cadastrar_cliente("Alice", "12345678900")
    banco.cadastrar_cliente("Bob", "98765432100")

    # Abrindo contas
    banco.abrir_conta("12345678900", "001")
    banco.abrir_conta("98765432100", "002")

    # Realizando operações
    banco.realizar_deposito("001", 1000)
    banco.realizar_saque("001", 200)
    banco.consultar_saldo("001")

    banco.realizar_transferencia("001", "002", 300)
    banco.consultar_saldo("001")
    banco.consultar_saldo("002")