from Entrada.Entrada import mostrar, ler_int, ler_novo, confirmar, executar_menu
from Tabelas.Aluno import Aluno
from TabelasDAO.AlunoDAO import AlunoDAO
from TabelasDAO.PlanoDAO import PlanoDAO


class MenuAluno:
    MENU = """
---------- ALUNOS ----------
 1 - Listar todos os alunos
 2 - Buscar aluno por nome
 3 - Inserir aluno
 4 - Atualizar aluno (por id)
 5 - Remover aluno (por id)
 6 - Cancelar matricula (procedure)
 7 - Contar alunos (function)
 0 - Voltar
----------------------------"""

    def __init__(self):
        self.dao = AlunoDAO()
        self.acoes = {
            "1": self.listar,
            "2": self.buscar,
            "3": self.inserir,
            "4": self.atualizar,
            "5": self.remover,
            "6": self.cancelar_matricula,
            "7": self.contar,
        }

    def executar(self):
        executar_menu(self.MENU, self.acoes)

    def listar(self):
        mostrar("Alunos:", self.dao.listar())

    def buscar(self):
        nome = input("Nome (ou parte do nome): ")
        mostrar(f"Alunos com '{nome}' no nome:", self.dao.buscar_por_nome(nome))

    def inserir(self):
        mostrar("Planos disponiveis:", PlanoDAO().listar())
        aluno = Aluno(
            input("Nome: "),
            input("CPF: "),
            input("Data de nascimento (AAAA-MM-DD): "),
            input("Telefone: "),
            ler_int("Id do plano: "),
        )
        novo_id = self.dao.inserir(aluno)
        if novo_id:
            print(f"Aluno inserido com id {novo_id}.")

    def atualizar(self):
        aluno = self.dao.buscar_por_id(ler_int("Id do aluno: "))
        if aluno is None:
            print("Aluno nao encontrado.")
            return
        print("Enter mantem o valor atual.")
        aluno.nome = ler_novo("Nome", aluno.nome)
        aluno.cpf = ler_novo("CPF", aluno.cpf)
        aluno.dataNascimento = ler_novo("Data de nascimento", aluno.dataNascimento)
        aluno.telefone = ler_novo("Telefone", aluno.telefone)
        aluno.idPlano = int(ler_novo("Id do plano", aluno.idPlano))
        print("Aluno atualizado." if self.dao.atualizar(aluno) else "Nada foi alterado.")

    def remover(self):
        aluno = self.dao.buscar_por_id(ler_int("Id do aluno: "))
        if aluno is None:
            print("Aluno nao encontrado.")
        elif confirmar(f"Remover {aluno.nome}?"):
            # Se o aluno tiver ficha, o trigger Impedir_Exclusao_Aluno bloqueia
            print("Aluno removido." if self.dao.remover(aluno.idAluno) else "Aluno nao removido.")

    def cancelar_matricula(self):
        aluno = self.dao.buscar_por_id(ler_int("Id do aluno: "))
        if aluno is None:
            print("Aluno nao encontrado.")
        elif confirmar(f"Cancelar a matricula de {aluno.nome} (apaga ficha e aluno)?"):
            print("Matricula cancelada." if self.dao.cancelar_matricula(aluno.idAluno)
                  else "Nao foi possivel cancelar.")

    def contar(self):
        print(f"Total de alunos: {self.dao.contar()}")