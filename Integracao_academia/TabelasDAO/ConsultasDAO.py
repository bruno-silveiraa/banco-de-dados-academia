from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection


class ConsultasDAO:
    def _consultar(self, sql, parametros=()):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        try:
            cursor.execute(sql, parametros)
            return cursor.fetchall()
        except Error as e:
            print(f"Erro na consulta: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    #1:1 - Aluno - Ficha_treino
    def alunos_e_fichas(self):
        sql = ("SELECT a.idAluno, a.nome, f.idFicha, f.objetivo, f.dataCriacao "
               "FROM Aluno a "
               "LEFT JOIN Ficha_treino f ON f.idAluno = a.idAluno "
               "ORDER BY a.idAluno")
        return self._consultar(sql)

    #1:N - Plano - Aluno
    def alunos_por_plano(self):
        sql = ("SELECT p.nome, p.valor, a.idAluno, a.nome "
               "FROM Plano p "
               "INNER JOIN Aluno a ON a.idPlano = p.idPlano "
               "ORDER BY p.nome, a.nome")
        return self._consultar(sql)

    def total_alunos_por_plano(self):
        sql = ("SELECT p.nome, COUNT(a.idAluno) "
               "FROM Plano p "
               "LEFT JOIN Aluno a ON a.idPlano = p.idPlano "
               "GROUP BY p.idPlano, p.nome "
               "ORDER BY COUNT(a.idAluno) DESC")
        return self._consultar(sql)

    #1:N - Professor - Treino
    def treinos_por_professor(self):
        sql = ("SELECT pr.nome, t.idTreino, t.nome, t.descricao "
               "FROM Professor pr "
               "INNER JOIN Treino t ON t.idProfessor = pr.idProfessor "
               "ORDER BY pr.nome, t.idTreino")
        return self._consultar(sql)

    #1:N - Professor - Professor
    def professores_e_supervisores(self):
        sql = ("SELECT p.nome, s.nome "
               "FROM Professor p "
               "LEFT JOIN Professor s ON p.idSupervisor = s.idProfessor "
               "ORDER BY p.idProfessor")
        return self._consultar(sql)

    #N:M - Treino - Exercicio
    def exercicios_por_treino(self, idTreino=None):
        sql = ("SELECT t.idTreino, t.nome, t.descricao, e.nome, e.grupoMuscular, "
               "       te.series, te.repeticoes "
               "FROM Treino t "
               "INNER JOIN Treino_exercicio te ON te.idTreino = t.idTreino "
               "INNER JOIN Exercicio e ON e.idExercicio = te.idExercicio ")
        if idTreino is not None:
            sql += "WHERE t.idTreino = %s "
            sql += "ORDER BY t.idTreino, e.nome"
            return self._consultar(sql, (idTreino,))
        sql += "ORDER BY t.idTreino, e.nome"
        return self._consultar(sql)
