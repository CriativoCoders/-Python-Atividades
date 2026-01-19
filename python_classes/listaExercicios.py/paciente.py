class Paciente:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.historico_consultas = []  # Inicializa uma lista vazia para o histórico de consultas

    def adicionar_consulta(self, data, descricao):
        """
        Adiciona uma nova consulta ao histórico do paciente.

        :param data: A data da consulta.
        :param descricao: Uma breve descrição da consulta.
        """
        consulta = {
            'data': data,
            'descricao': descricao
        }
        self.historico_consultas.append(consulta)
        print(f"Consulta adicionada: {data} - {descricao}")

    def exibir_historico_consultas(self):
        """
        Exibe o histórico de consultas do paciente.
        """
        if not self.historico_consultas:
            print(f"{self.nome} não possui consultas registradas.")
            return

        print(f"Histórico de consultas de {self.nome}:")
        for consulta in self.historico_consultas:
            print(f"Data: {consulta['data']}, Descrição: {consulta['descricao']}")


# Exemplo de uso
if __name__ == "__main__":
    paciente1 = Paciente("Maria Oliveira", 30)

    paciente1.exibir_historico_consultas()  # Exibe histórico vazio

    paciente1.adicionar_consulta("2023-01-15", "Consulta de rotina")
    paciente1.adicionar_consulta("2023-03-10", "Consulta com especialista")

    paciente1.exibir_historico_consultas()  # Exibe histórico com as consultas