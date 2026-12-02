from Entrada.Entrada import executar_menu
from Menu.MenuAluno import MenuAluno
from Menu.MenuPlano import MenuPlano
from Menu.MenuFichaTreino import MenuFichaTreino
from Menu.MenuProfessor import MenuProfessor
from Menu.MenuTreino import MenuTreino
from Menu.MenuExercicio import MenuExercicio
from Menu.MenuTreinoExercicios import MenuTreinoExercicio
from Menu.MenuConsulta import MenuConsultas

MENU = """
========== Academia - Python + MySQL ==========
 1 - Alunos
 2 - Planos
 3 - Fichas de treino
 4 - Professores
 5 - Treinos
 6 - Exercicios
 7 - Exercicios de um treino
 8 - Consultas com JOIN 
 0 - Sair
==============================================="""

ACOES = {
    "1": MenuAluno().executar,
    "2": MenuPlano().executar,
    "3": MenuFichaTreino().executar,
    "4": MenuProfessor().executar,
    "5": MenuTreino().executar,
    "6": MenuExercicio().executar,
    "7": MenuTreinoExercicio().executar,
    "8": MenuConsultas().executar,
}


def main():
    executar_menu(MENU, ACOES)
    print("Voce escolher sair")


if __name__ == "__main__":
    main()
