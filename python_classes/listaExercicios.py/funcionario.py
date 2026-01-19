class Funcionario:
    def __init__(self, nome, salario, cargo):
        self.nome = nome
        self.salario = salario
        self.cargo = cargo

    def calcular_salario_liquido(self, taxa_imposto, valor_beneficios):
        """
        Calcula o salário líquido do funcionário.

        :param taxa_imposto: A porcentagem de imposto a ser descontada do salário.
        :param valor_beneficios: O valor total dos benefícios a serem descontados.
        :return: O salário líquido após descontos.
        """
        desconto_imposto = self.salario * (taxa_imposto / 100)
        salario_liquido = self.salario - desconto_imposto - valor_beneficios
        return salario_liquido

    def __str__(self):
        return f"Funcionário: {self.nome}, Cargo: {self.cargo}, Salário: R${self.salario:.2f}"


# Exemplo de uso
if __name__ == "__main__":
    funcionario1 = Funcionario("Talita Cristina", 5000, "Desenvolvedora")
    taxa_imposto = 15  # 15% de imposto
    valor_beneficios = 300  # R$300 de benefícios

    salario_liquido = funcionario1.calcular_salario_liquido(taxa_imposto, valor_beneficios)
    print(funcionario1)
    print(f"Salário líquido: R${salario_liquido:.2f}")