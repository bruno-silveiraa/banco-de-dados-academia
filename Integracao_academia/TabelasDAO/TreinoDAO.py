from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection
from Tabelas.Treino import Treino


class TreinoDAO:

    def inserir(self, treino):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "INSERT INTO Treino (nome, descricao, idProfessor) VALUES (%s, %s, %s)"
        try:
            cursor.execute(sql, (treino.nome, treino.descricao, treino.idProfessor))
            conn.commit()
            treino.idTreino = cursor.lastrowid
            return treino.idTreino
        except Error as e:
            print(f"Erro ao inserir treino: {e}")
            conn.rollback()
            return None
        finally:
            close_connection(conn, cursor)

    def listar(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = "SELECT idTreino, nome, descricao, idProfessor FROM Treino ORDER BY idTreino"
        try:
            cursor.execute(sql)
            return [Treino(nome, descricao, idProf, idTreino)
                    for (idTreino, nome, descricao, idProf) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar treinos: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def buscar_por_id(self, idTreino):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "SELECT idTreino, nome, descricao, idProfessor FROM Treino WHERE idTreino = %s"
        try:
            cursor.execute(sql, (idTreino,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            idTreino, nome, descricao, idProf = linha
            return Treino(nome, descricao, idProf, idTreino)
        except Error as e:
            print(f"Erro ao buscar treino: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def listar_por_professor(self, idProfessor):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idTreino, nome, descricao, idProfessor FROM Treino "
               "WHERE idProfessor = %s ORDER BY idTreino")
        try:
            cursor.execute(sql, (idProfessor,))
            return [Treino(nome, descricao, idProf, idTreino)
                    for (idTreino, nome, descricao, idProf) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar treinos do professor: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def atualizar(self, treino):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "UPDATE Treino SET nome = %s, descricao = %s, idProfessor = %s WHERE idTreino = %s"
        try:
            cursor.execute(sql, (treino.nome, treino.descricao, treino.idProfessor, treino.idTreino))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao atualizar treino: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def remover(self, idTreino):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "DELETE FROM Treino WHERE idTreino = %s"
        try:
            cursor.execute(sql, (idTreino,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            # Falha se o treino ainda tiver exercicios em Treino_exercicio (FK)
            print(f"Erro ao remover treino: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)