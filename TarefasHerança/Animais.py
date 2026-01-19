class animal:
    def __init__(self, nome):
        self.nome = nome

    def fazer_som(self):
        print("Som generico")

class cachorro(animal):
    def fazer_som(self):
        print(f"{self.nome},faz AU AU !")

class gato (animal):
    def fazer_som(self):
        print(f"{self.nome},faz miau!")

# introduzindo a herança.

meu_cachorro = cachorro("Rex")
meu_gato = gato("Felix")

meu_cachorro.fazer_som()
meu_gato.fazer_som()