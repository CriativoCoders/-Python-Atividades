# Em uma classe eu posso definir oque pode acontecer com todos os meus atributos dentro dela 

class ControleRemoto:
    def __init__(self, cor, altura, profundidade, largura):
        self.cor = cor
        self.altura = altura
        self.profundidade = profundidade
        self.altura = largura

    def Passar_Canal(self, botao):
        if botao == "+":
            print("Aumentar canal")
        elif botao == "-":
            print("Diminuir Canal")





