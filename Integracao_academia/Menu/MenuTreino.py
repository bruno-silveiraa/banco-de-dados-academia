from Entrada.Entrada import mostrar, ler_int, ler_novo, confirmar, executar_menu
from Tabelas.Treino import Treino
from TabelasDAO.TreinoDAO import TreinoDAO


class MenuTreino:
    MENU = """
---------- TREINOS ----------
 1 - Listar todos os treinos
 2 - Buscar treinos de um professor
 3 - Inserir treino
 4 - Atualizar treino (por id)
 5 - Remover treino (por id)
 0 - Voltar
-----------------------------"""

    def __init__(self):
        self.dao = TreinoDAO()
        self.acoes = {
            "1": self.listar,
            "2": self.buscar,
            "3": self.inserir,
            "4": self.atualizar,
            "5": self.remover,
        }

    def executar(self):
        executar_menu(self.MENU, self.acoes)

    def listar(self):
        mostrar("Treinos:", self.dao.listar())

    def buscar(self):
        id_prof = ler_int("Id do professor: ")
        mostrar(f"Treinos do professor {id_prof}:", self.dao.listar_por_professor(id_prof))

    def inserir(self):
        treino = Treino(input("Nome: "), input("Descricao: "), ler_int("Id do professor: "))
        novo_id = self.dao.inserir(treino)
        if novo_id:
            print(f"Treino inserido com id {novo_id}.")

    def atualizar(self):
        treino = self.dao.buscar_por_id(ler_int("Id do treino: "))
        if treino is None:
            print("Treino nao encontrado.")
            return
        print("Enter mantem o valor atual.")
        treino.nome = ler_novo("Nome", treino.nome)
        treino.descricao = ler_novo("Descricao", treino.descricao)
        treino.idProfessor = int(ler_novo("Id do professor", treino.idProfessor))
        print("Treino atualizado." if self.dao.atualizar(treino) else "Nada foi alterado.")

    def remover(self):
        treino = self.dao.buscar_por_id(ler_int("Id do treino: "))
        if treino is None:
            print("Treino nao encontrado.")
        elif confirmar(f"Remover {treino.nome} - {treino.descricao}?"):
            print("Treino removido." if self.dao.remover(treino.idTreino) else "Treino nao removido.")