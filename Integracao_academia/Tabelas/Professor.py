class Professor:
    def __init__(self, nome, cpf, especialidade, idSupervisor=None, idProfessor=None):
        self.idProfessor = idProfessor
        self.nome = nome
        self.cpf = cpf
        self.especialidade = especialidade
        self.idSupervisor = idSupervisor  #FK - Professor (autorrelacionamento), pode ser None

#Mostrando em srting o resultado do nome do professor e sua especialidade
    def __str__(self):
        sup = self.idSupervisor if self.idSupervisor is not None else "nenhum"
        return f"[{self.idProfessor}] {self.nome} | {self.especialidade} | Supervisor: {sup}"