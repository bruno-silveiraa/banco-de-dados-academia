from Entrada.Entrada import mostrar, ler_int, ler_novo, confirmar, executar_menu
from Tabelas.Exercicio import Exercicio
from TabelasDAO.ExercicioDAO import ExercicioDAO

class MenuExercicio:
    MENU = """
---------- EXERCICIOS ----------
 1 - Listar todos os exercicios
 2 - Buscar exercicios por grupo muscular
 3 - Inserir exercicio
 4 - Atualizar exercicio (por id)
 5 - Remover exercicio (por id)
 0 - Voltar
--------------------------------"""

    def __init__(self):
        self.dao = ExercicioDAO()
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
        mostrar("Exercicios:", self.dao.listar())

    def buscar(self):
        grupo = input("Grupo muscular: ")
        mostrar(f"Exercicios de {grupo}:", self.dao.buscar_por_grupo(grupo))

    def inserir(self):
        exercicio = Exercicio(input("Nome: "), input("Grupo muscular: "))
        novo_id = self.dao.inserir(exercicio)
        if novo_id:
            print(f"Exercicio inserido com id {novo_id}.")

    def atualizar(self):
        exercicio = self.dao.buscar_por_id(ler_int("Id do exercicio: "))
        if exercicio is None:
            print("Exercicio nao encontrado.")
            return
        print("Enter mantem o valor atual.")
        exercicio.nome = ler_novo("Nome", exercicio.nome)
        exercicio.grupoMuscular = ler_novo("Grupo muscular", exercicio.grupoMuscular)
        print("Exercicio atualizado." if self.dao.atualizar(exercicio) else "Nada foi alterado.")

    def remover(self):
        exercicio = self.dao.buscar_por_id(ler_int("Id do exercicio: "))
        if exercicio is None:
            print("Exercicio nao encontrado.")
        elif confirmar(f"Remover {exercicio.nome}?"):
            print("Exercicio removido." if self.dao.remover(exercicio.idExercicio)
                  else "Exercicio nao removido.")