from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection
from Tabelas.TreinoExercicio import TreinoExercicio


class TreinoExercicioDAO:
    # Como a chave primaria eh composta, buscar/atualizar/remover
    # Sempre usam os DOIS ids: idTreino E idExercicio.

    def inserir(self, te):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = ("INSERT INTO Treino_exercicio (idTreino, idExercicio, series, repeticoes) "
               "VALUES (%s, %s, %s, %s)")
        try:
            cursor.execute(sql, (te.idTreino, te.idExercicio, te.series, te.repeticoes))
            conn.commit()
            return True  # sem AUTO_INCREMENT, entao nao ha lastrowid
        except Error as e:
            # Falha se o par (idTreino, idExercicio) ja existir ou se algum id nao existir
            print(f"Erro ao adicionar exercicio ao treino: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def listar(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idTreino, idExercicio, series, repeticoes "
               "FROM Treino_exercicio ORDER BY idTreino, idExercicio")
        try:
            cursor.execute(sql)
            return [TreinoExercicio(idT, idE, s, r) for (idT, idE, s, r) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar treino_exercicio: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def buscar(self, idTreino, idExercicio):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = ("SELECT idTreino, idExercicio, series, repeticoes FROM Treino_exercicio "
               "WHERE idTreino = %s AND idExercicio = %s")
        try:
            cursor.execute(sql, (idTreino, idExercicio))
            linha = cursor.fetchone()
            return TreinoExercicio(*linha) if linha else None
        except Error as e:
            print(f"Erro ao buscar treino_exercicio: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def listar_exercicios_do_treino(self, idTreino):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT nome_exercicio, grupoMuscular, series, repeticoes "
               "FROM View_Exercicios_Treinos WHERE idTreino = %s")
        try:
            cursor.execute(sql, (idTreino,))
            return cursor.fetchall()
        except Error as e:
            print(f"Erro ao listar exercicios do treino: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def atualizar(self, te):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = ("UPDATE Treino_exercicio SET series = %s, repeticoes = %s "
               "WHERE idTreino = %s AND idExercicio = %s")
        try:
            cursor.execute(sql, (te.series, te.repeticoes, te.idTreino, te.idExercicio))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao atualizar treino_exercicio: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def remover(self, idTreino, idExercicio):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "DELETE FROM Treino_exercicio WHERE idTreino = %s AND idExercicio = %s"
        try:
            cursor.execute(sql, (idTreino, idExercicio))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao remover exercicio do treino: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)