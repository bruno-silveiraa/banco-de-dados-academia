from Entrada.Entrada import mostrar, ler_int, ler_novo, confirmar, executar_menu
from Tabelas.Professor import Professor
from TabelasDAO.ProfessorDAO import ProfessorDAO


class MenuProfessor:
    MENU = """
---------- PROFESSORES ----------
 1 - Listar todos os professores
 2 - Buscar supervisionados de um professor
 3 - Inserir professor
 4 - Atualizar professor (por id)
 5 - Promover professor (procedure)
 6 - Remover professor (por id)
 0 - Voltar
---------------------------------"""

    def __init__(self):
        self.dao = ProfessorDAO()
        self.acoes = {
            "1": self.listar,
            "2": self.buscar,
            "3": self.inserir,
            "4": self.atualizar,
            "5": self.promover,
            "6": self.remover,
        }

    def executar(self):
        executar_menu(self.MENU, self.acoes)

    def listar(self):
        mostrar("Professores:", self.dao.listar())

    def buscar(self):
        id_sup = ler_int("Id do supervisor: ")
        mostrar(f"Professores supervisionados por {id_sup}:", self.dao.listar_supervisionados(id_sup))

    def inserir(self):
        nome = input("Nome: ")
        cpf = input("CPF: ")
        especialidade = input("Especialidade: ")
        sup = input("Id do supervisor (Enter = nenhum): ").strip()
        professor = Professor(nome, cpf, especialidade, int(sup) if sup else None)
        novo_id = self.dao.inserir(professor)
        if novo_id:
            print(f"Professor inserido com id {novo_id}.")

    def atualizar(self):
        professor = self.dao.buscar_por_id(ler_int("Id do professor: "))
        if professor is None:
            print("Professor nao encontrado.")
            return
        print("Enter mantem o valor atual.")
        professor.nome = ler_novo("Nome", professor.nome)
        professor.cpf = ler_novo("CPF", professor.cpf)
        professor.especialidade = ler_novo("Especialidade", professor.especialidade)
        atual = professor.idSupervisor if professor.idSupervisor is not None else 0
        sup = int(ler_novo("Id do supervisor (0 = nenhum)", atual))
        professor.idSupervisor = None if sup == 0 else sup
        print("Professor atualizado." if self.dao.atualizar(professor) else "Nada foi alterado.")

    def promover(self):
        professor = self.dao.buscar_por_id(ler_int("Id do professor: "))
        if professor is None:
            print("Professor nao encontrado.")
        else:
            print("Professor promovido." if self.dao.promover(professor.idProfessor)
                  else "Nao foi possivel promover.")

    def remover(self):
        professor = self.dao.buscar_por_id(ler_int("Id do professor: "))
        if professor is None:
            print("Professor nao encontrado.")
        elif confirmar(f"Remover {professor.nome}?"):
            print("Professor removido." if self.dao.remover(professor.idProfessor)
                  else "Professor nao removido.")