from Entrada.Entrada import mostrar, ler_int, ler_novo, confirmar, executar_menu
from Tabelas.TreinoExercicio import TreinoExercicio
from TabelasDAO.TreinoExercicioDAO import TreinoExercicioDAO


class MenuTreinoExercicio:
    MENU = """
---------- EXERCICIOS DE UM TREINO ----------
 1 - Listar todos os registros
 2 - Buscar exercicios de um treino
 3 - Adicionar exercicio a um treino
 4 - Alterar series/repeticoes (por treino e exercicio)
 5 - Remover exercicio de um treino (por treino e exercicio)
 0 - Voltar
---------------------------------------------"""

    def __init__(self):
        self.dao = TreinoExercicioDAO()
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
        mostrar("Treino x Exercicio:", self.dao.listar())

    def buscar(self):
        id_treino = ler_int("Id do treino: ")
        print(f"\nExercicios do treino {id_treino}:")
        linhas = self.dao.listar_exercicios_do_treino(id_treino)
        if not linhas:
            print("  (nenhum registro)")
        for nome, grupo, series, repeticoes in linhas:
            print(f"  {nome} ({grupo}): {series}x{repeticoes}")

    def inserir(self):
        te = TreinoExercicio(
            ler_int("Id do treino: "),
            ler_int("Id do exercicio: "),
            ler_int("Series: "),
            ler_int("Repeticoes: "),
        )
        if self.dao.inserir(te):
            print("Exercicio adicionado ao treino.")

    def atualizar(self):
        # Chave composta: precisa dos dois ids
        te = self.dao.buscar(ler_int("Id do treino: "), ler_int("Id do exercicio: "))
        if te is None:
            print("Esse exercicio nao esta nesse treino.")
            return
        print("Enter mantem o valor atual.")
        te.series = int(ler_novo("Series", te.series))
        te.repeticoes = int(ler_novo("Repeticoes", te.repeticoes))
        print("Atualizado." if self.dao.atualizar(te) else "Nada foi alterado.")

    def remover(self):
        te = self.dao.buscar(ler_int("Id do treino: "), ler_int("Id do exercicio: "))
        if te is None:
            print("Esse exercicio nao esta nesse treino.")
        elif confirmar(f"Remover ({te})?"):
            print("Removido." if self.dao.remover(te.idTreino, te.idExercicio) else "Nada foi removido.")