class Energetico:
    def __init__(self, Marca, Sabor, Preco):
        self.Marca_energetico = Marca
        self.Sabor_energetico = Sabor
        self.Preco_energetico = Preco

    def Tomar_energetico(self):
        print(f"O energetico {self.Marca_energetico} sabor {self.Sabor_energetico} foi comprado no valor de {self.Preco_energetico}")

Sabor_Tourina = Energetico("Moster", "Tourina", "12,00")
Sabor_Melancia = Energetico("Red bull", "Melancia", "7,00")
Sabor_Pessego = Energetico("Bally", "Pessego", "9,00")

Sabor_Melancia.Tomar_energetico() 