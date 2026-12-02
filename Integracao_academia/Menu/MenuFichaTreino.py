from Entrada.Entrada import mostrar, ler_int, ler_novo, confirmar, executar_menu
from Tabelas.FichaTreino import FichaTreino
from TabelasDAO.FichaTreinoDAO import FichaTreinoDAO


class MenuFichaTreino:
    MENU = """
---------- FICHAS DE TREINO ----------
 1 - Listar todas as fichas
 2 - Buscar ficha de um aluno
 3 - Inserir ficha
 4 - Atualizar ficha (por id)
 5 - Remover ficha (por id)
 0 - Voltar
--------------------------------------"""

    def __init__(self):
        self.dao = FichaTreinoDAO()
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
        mostrar("Fichas de treino:", self.dao.listar())

    def buscar(self):
        ficha = self.dao.buscar_por_aluno(ler_int("Id do aluno: "))
        print(ficha if ficha else "Esse aluno nao tem ficha.")

    def inserir(self):
        ficha = FichaTreino(
            input("Data de criacao (AAAA-MM-DD): "),
            input("Objetivo: "),
            ler_int("Id do aluno: "),
        )
        novo_id = self.dao.inserir(ficha)
        if novo_id:
            print(f"Ficha inserida com id {novo_id}.")

    def atualizar(self):
        ficha = self.dao.buscar_por_id(ler_int("Id da ficha: "))
        if ficha is None:
            print("Ficha nao encontrada.")
            return
        print("Enter mantem o valor atual.")
        ficha.dataCriacao = ler_novo("Data de criacao", ficha.dataCriacao)
        ficha.objetivo = ler_novo("Objetivo", ficha.objetivo)
        ficha.idAluno = int(ler_novo("Id do aluno", ficha.idAluno))
        print("Ficha atualizada." if self.dao.atualizar(ficha) else "Nada foi alterado.")

    def remover(self):
        ficha = self.dao.buscar_por_id(ler_int("Id da ficha: "))
        if ficha is None:
            print("Ficha nao encontrada.")
        elif confirmar(f"Remover a ficha {ficha.idFicha} (aluno {ficha.idAluno})?"):
            print("Ficha removida." if self.dao.remover(ficha.idFicha) else "Ficha nao removida.")