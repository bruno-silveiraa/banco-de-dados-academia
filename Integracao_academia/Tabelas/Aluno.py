class Aluno:
    def __init__(self, nome, cpf, dataNascimento, telefone, idPlano, idAluno=None):
        self.idAluno = idAluno
        self.nome = nome
        self.cpf = cpf
        self.dataNascimento = dataNascimento  #datetime.date ou string 'AAAA-MM-DD'
        self.telefone = telefone
        self.idPlano = idPlano                #FK - Plano

    def __str__(self):
        return (f"[{self.idAluno}] {self.nome} | CPF: {self.cpf} | "
                f"Nasc.: {self.dataNascimento} | Tel.: {self.telefone} | Plano: {self.idPlano}")