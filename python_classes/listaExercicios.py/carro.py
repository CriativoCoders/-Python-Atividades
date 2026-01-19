class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidade_atual = 0  # Velocidade inicial é 0

    def acelerar(self, incremento):
        """
        Aumenta a velocidade atual do carro.

        :param incremento: A quantidade a ser adicionada à velocidade atual.
        """
        self.velocidade_atual += incremento
        print(f"Acelerando... Velocidade atual: {self.velocidade_atual} km/h")

    def frear(self, decremento):
        """
        Diminui a velocidade atual do carro.

        :param decremento: A quantidade a ser subtraída da velocidade atual.
        """
        if self.velocidade_atual - decremento < 0:
            self.velocidade_atual = 0
        else:
            self.velocidade_atual -= decremento
        print(f"Freando... Velocidade atual: {self.velocidade_atual} km/h")

    def exibir_velocidade(self):
        """
        Exibe a velocidade atual do carro.
        """
        print(f"Velocidade atual do {self.marca} {self.modelo}: {self.velocidade_atual} km/h")


# Exemplo de uso
if __name__ == "__main__":
    carro1 = Carro("Toyota", "Corolla")

    carro1.exibir_velocidade()
    carro1.acelerar(50)
    carro1.acelerar(30)
    carro1.frear(20)
    carro1.frear(70)  # Tentativa de frear além da velocidade atual
    carro1.exibir_velocidade()