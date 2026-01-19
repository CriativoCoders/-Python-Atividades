class Bebida:
    def __init__(self, Nome, Sabor, Descricao):
        self.Bebida_Nome = Nome
        self.Bebida_Sabor = Sabor
        self.Bebida_Descrição = Descricao

    def Escolher_bebida(self):
        print(f" bebida {self.Bebida_Nome} sabor {self.Bebida_Sabor}, {self.Bebida_Descricao} foi selecionada ")


Tomar_Cerveja = Bebida("Skoll", "Puro Malte", "Alcolica")
Tomar_Energetico = Bebida("Energetico", "Tourina", "Alto em açucares")
Tomar_Suco = Bebida("Suco", "Laranja", "Natural 0 conservantes")

Tomar_Cerveja.Escolher_bebida()


        