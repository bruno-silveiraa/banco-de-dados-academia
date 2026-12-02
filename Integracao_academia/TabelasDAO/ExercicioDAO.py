from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection
from Tabelas.Exercicio import Exercicio


class ExercicioDAO:

    def inserir(self, exercicio):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "INSERT INTO Exercicio (nome, grupoMuscular) VALUES (%s, %s)"
        try:
            cursor.execute(sql, (exercicio.nome, exercicio.grupoMuscular))
            conn.commit()
            exercicio.idExercicio = cursor.lastrowid
            return exercicio.idExercicio
        except Error as e:
            print(f"Erro ao inserir exercicio: {e}")
            conn.rollback()
            return None
        finally:
            close_connection(conn, cursor)

    def listar(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = "SELECT idExercicio, nome, grupoMuscular FROM Exercicio ORDER BY idExercicio"
        try:
            cursor.execute(sql)
            return [Exercicio(nome, grupo, idEx)
                    for (idEx, nome, grupo) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar exercicios: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def buscar_por_id(self, idExercicio):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "SELECT idExercicio, nome, grupoMuscular FROM Exercicio WHERE idExercicio = %s"
        try:
            cursor.execute(sql, (idExercicio,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            idEx, nome, grupo = linha
            return Exercicio(nome, grupo, idEx)
        except Error as e:
            print(f"Erro ao buscar exercicio: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def buscar_por_grupo(self, grupoMuscular):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idExercicio, nome, grupoMuscular FROM Exercicio "
               "WHERE grupoMuscular = %s ORDER BY nome")
        try:
            cursor.execute(sql, (grupoMuscular,))
            return [Exercicio(nome, grupo, idEx)
                    for (idEx, nome, grupo) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao buscar exercicios por grupo: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def atualizar(self, exercicio):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "UPDATE Exercicio SET nome = %s, grupoMuscular = %s WHERE idExercicio = %s"
        try:
            cursor.execute(sql, (exercicio.nome, exercicio.grupoMuscular, exercicio.idExercicio))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao atualizar exercicio: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def remover(self, idExercicio):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "DELETE FROM Exercicio WHERE idExercicio = %s"
        try:
            cursor.execute(sql, (idExercicio,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            # Falha se o exercicio estiver em algum treino (FK em Treino_exercicio)
            print(f"Erro ao remover exercicio: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)