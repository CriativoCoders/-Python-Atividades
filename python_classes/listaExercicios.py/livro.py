class Livro:
    def __init__(self, titulo, autor, numero_de_paginas):
        self.titulo = titulo
        self.autor = autor
        self.numero_de_paginas = numero_de_paginas
        self.disponivel = True  # Inicialmente, o livro está disponível

    def emprestar(self):
        """
        Empresta o livro, se estiver disponível.
        """
        if self.disponivel:
            self.disponivel = False
            print(f"O livro '{self.titulo}' foi emprestado.")
        else:
            print(f"O livro '{self.titulo}' não está disponível para empréstimo.")

    def devolver(self):
        """
        Devolve o livro, tornando-o disponível novamente.
        """
        if not self.disponivel:
            self.disponivel = True
            print(f"O livro '{self.titulo}' foi devolvido.")
        else:
            print(f"O livro '{self.titulo}' já está disponível.")

    def verificar_disponibilidade(self):
        """
        Verifica se o livro está disponível.

        :return: True se o livro estiver disponível, False caso contrário.
        """
        return self.disponivel

    def __str__(self):
        return f"Livro: '{self.titulo}', Autor: {self.autor}, Páginas: {self.numero_de_paginas}, Disponível: {'Sim' if self.disponivel else 'Não'}"


# Exemplo de uso
if __name__ == "__main__":
    livro1 = Livro("1984", "George Orwell", 328)

    print(livro1)  # Exibe informações do livro
    livro1.emprestar()  # Empresta o livro
    print(livro1)  # Verifica disponibilidade após o empréstimo
    livro1.emprestar()  # Tenta emprestar novamente
    livro1.devolver()  # Devolve o livro
    print(livro1)  # Verifica disponibilidade após a devolução