class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def calcular_valor_total_em_estoque(self):
        """
        Calcula o valor total do produto em estoque.

        :return: O valor total em estoque.
        """
        return self.preco * self.quantidade

    def verificar_disponibilidade(self):
        """
        Verifica se o produto está disponível em estoque.

        :return: True se o produto estiver disponível, False caso contrário.
        """
        return self.quantidade > 0

    def __str__(self):
        return f"Produto: {self.nome}, Preço: R${self.preco:.2f}, Quantidade em Estoque: {self.quantidade}"


# Exemplo de uso
if __name__ == "__main__":
    produto1 = Produto("Camiseta", 49.90, 10)
    produto2 = Produto("Calça", 89.90, 0)

    print(produto1)
    print(f"Valor total em estoque: R${produto1.calcular_valor_total_em_estoque():.2f}")
    print(f"Disponível: {'Sim' if produto1.verificar_disponibilidade() else 'Não'}")

    print("\n" + str(produto2))
    print(f"Valor total em estoque: R${produto2.calcular_valor_total_em_estoque():.2f}")
    print(f"Disponível: {'Sim' if produto2.verificar_disponibilidade() else 'Não'}")