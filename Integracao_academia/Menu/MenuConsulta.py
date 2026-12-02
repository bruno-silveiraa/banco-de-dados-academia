from Entrada.Entrada import executar_menu
from TabelasDAO.ConsultasDAO import ConsultasDAO

class MenuConsultas:
    MENU = """
---------- CONSULTAS COM JOIN ----------
 1 - 1:1 - Alunos e suas fichas
 2 - 1:N - Alunos por plano / treinos por professor
 3 - N:M - Exercicios de cada treino
 0 - Voltar
----------------------------------------"""

    def __init__(self):
        self.dao = ConsultasDAO()
        self.acoes = {
            "1": self.join_1_1,
            "2": self.join_1_n,
            "3": self.join_n_m,
        }

    def executar(self):
        executar_menu(self.MENU, self.acoes)

    def join_1_1(self):
        print("\n[1:1] Aluno <-> Ficha de treino (LEFT JOIN):")
        for id_aluno, nome, id_ficha, objetivo, data in self.dao.alunos_e_fichas():
            if id_ficha is None:
                print(f"  [{id_aluno}] {nome} -> SEM FICHA")
            else:
                print(f"  [{id_aluno}] {nome} -> Ficha {id_ficha}: {objetivo} ({data})")

    def join_1_n(self):
        print("\n[1:N] Plano -> Alunos (INNER JOIN):")
        for plano, valor, id_aluno, aluno in self.dao.alunos_por_plano():
            print(f"  {plano} (R$ {valor}) -> [{id_aluno}] {aluno}")
        print("\n[1:N] Total de alunos por plano (LEFT JOIN + GROUP BY):")
        for plano, total in self.dao.total_alunos_por_plano():
            print(f"  {plano}: {total} aluno(s)")
        print("\n[1:N] Professor -> Treinos (INNER JOIN):")
        for professor, id_treino, treino, descricao in self.dao.treinos_por_professor():
            print(f"  {professor} -> [{id_treino}] {treino} - {descricao}")
        print("\n[1:N] Professor -> Supervisor (SELF JOIN):")
        for professor, supervisor in self.dao.professores_e_supervisores():
            print(f"  {professor} -> supervisor: {supervisor or '(nenhum)'}")

    def join_n_m(self):
        print("\n[N:M] Treino <-> Exercicio via Treino_exercicio (2 INNER JOIN):")
        for id_t, treino, descricao, exercicio, grupo, series, reps in self.dao.exercicios_por_treino():
            print(f"  [{id_t}] {treino} ({descricao}) -> {exercicio} [{grupo}] {series}x{reps}")