class Treino:
    def __init__(self, nome, descricao, idProfessor, idTreino=None):
        self.idTreino = idTreino
        self.nome = nome
        self.descricao = descricao
        self.idProfessor = idProfessor  #FK - Professor

    def __str__(self):
        return f"[{self.idTreino}] {self.nome} - {self.descricao} | Professor: {self.idProfessor}"