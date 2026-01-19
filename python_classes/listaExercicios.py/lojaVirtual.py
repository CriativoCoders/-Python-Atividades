class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f"{self.nome} - R${self.preco:.2f}"


class Carrinho:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, produto):
        self.produtos.append(produto)
        print(f"Produto '{produto.nome}' adicionado ao carrinho.")

    def remover_produto(self, produto):
        if produto in self.produtos:
            self.produtos.remove(produto)
            print(f"Produto '{produto.nome}' removido do carrinho.")
        else:
            print(f"Produto '{produto.nome}' não está no carrinho.")

    def calcular_total(self):
        total = sum(produto.preco for produto in self.produtos)
        return total

    def aplicar_desconto(self, percentual):
        total = self.calcular_total()
        desconto = total * (percentual / 100)
        total_com_desconto = total - desconto
        return total_com_desconto


class LojaVirtual:
    def __init__(self):
        self.produtos = []
        self.carrinho = Carrinho()

    def cadastrar_produto(self, nome, preco):
        produto = Produto(nome, preco)
        self.produtos.append(produto)
        print(f"Produto '{nome}' cadastrado com sucesso.")

    def listar_produtos(self):
        print("Produtos disponíveis:")
        for produto in self.produtos:
            print(produto)

    def adicionar_ao_carrinho(self, nome_produto):
        for produto in self.produtos:
            if produto.nome == nome_produto:
                self.carrinho.adicionar_produto(produto)
                return
        print(f"Produto '{nome_produto}' não encontrado.")

    def calcular_total_compra(self, aplicar_desconto=0):
        total = self.carrinho.calcular_total()
        if aplicar_desconto > 0:
            total = self.carrinho.aplicar_desconto(aplicar_desconto)
        return total


# Exemplo de uso
if __name__ == "__main__":
    loja = LojaVirtual()

    # Cadastrando produtos
    loja.cadastrar_produto("Camiseta", 49.90)
    loja.cadastrar_produto("Calça", 89.90)
    loja.cadastrar_produto("Tênis", 199.90)

    # Listando produtos
    loja.listar_produtos()

    # Adicionando produtos ao carrinho
    loja.adicionar_ao_carrinho("Camiseta")
    loja.adicionar_ao_carrinho("Calça")

    # Calculando total da compra sem desconto
    total_sem_desconto = loja.calcular_total_compra()
    print(f"Total da compra (sem desconto): R${total_sem_desconto:.2f}")

    # Calculando total da compra com desconto
    total_com_desconto = loja.calcular_total_compra(aplicar_desconto=10)  # 10% de desconto
    print(f"Total da compra (com 10% de desconto): R${total_com_desconto:.2f}")