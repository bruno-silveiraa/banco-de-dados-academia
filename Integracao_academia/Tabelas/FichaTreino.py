class FichaTreino:
    def __init__(self, dataCriacao, objetivo, idAluno, idFicha=None):
        self.idFicha = idFicha
        self.dataCriacao = dataCriacao
        self.objetivo = objetivo
        self.idAluno = idAluno  #FK - Aluno (UNIQUE: 1 ficha por aluno)

    def __str__(self):
        return f"[{self.idFicha}] Aluno {self.idAluno} | {self.objetivo} | criada em {self.dataCriacao}"