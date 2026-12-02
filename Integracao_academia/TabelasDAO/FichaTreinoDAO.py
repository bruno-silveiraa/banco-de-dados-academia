from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection
from Tabelas.FichaTreino import FichaTreino


class FichaTreinoDAO:

    def inserir(self, ficha):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "INSERT INTO Ficha_treino (dataCriacao, objetivo, idAluno) VALUES (%s, %s, %s)"
        try:
            cursor.execute(sql, (ficha.dataCriacao, ficha.objetivo, ficha.idAluno))
            conn.commit()
            ficha.idFicha = cursor.lastrowid
            return ficha.idFicha
        except Error as e:
            # Falha se o aluno ja tiver ficha (idAluno e UNIQUE)
            print(f"Erro ao inserir ficha: {e}")
            conn.rollback()
            return None
        finally:
            close_connection(conn, cursor)

    def listar(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = "SELECT idFicha, dataCriacao, objetivo, idAluno FROM Ficha_treino ORDER BY idFicha"
        try:
            cursor.execute(sql)
            return [FichaTreino(dataCriacao, objetivo, idAluno, idFicha)
                    for (idFicha, dataCriacao, objetivo, idAluno) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar fichas: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def buscar_por_id(self, idFicha):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "SELECT idFicha, dataCriacao, objetivo, idAluno FROM Ficha_treino WHERE idFicha = %s"
        try:
            cursor.execute(sql, (idFicha,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            idFicha, dataCriacao, objetivo, idAluno = linha
            return FichaTreino(dataCriacao, objetivo, idAluno, idFicha)
        except Error as e:
            print(f"Erro ao buscar ficha: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def buscar_por_aluno(self, idAluno):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "SELECT idFicha, dataCriacao, objetivo, idAluno FROM Ficha_treino WHERE idAluno = %s"
        try:
            cursor.execute(sql, (idAluno,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            idFicha, dataCriacao, objetivo, idAluno = linha
            return FichaTreino(dataCriacao, objetivo, idAluno, idFicha)
        except Error as e:
            print(f"Erro ao buscar ficha do aluno: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def atualizar(self, ficha):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "UPDATE Ficha_treino SET dataCriacao = %s, objetivo = %s, idAluno = %s WHERE idFicha = %s"
        try:
            cursor.execute(sql, (ficha.dataCriacao, ficha.objetivo, ficha.idAluno, ficha.idFicha))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao atualizar ficha: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def remover(self, idFicha):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "DELETE FROM Ficha_treino WHERE idFicha = %s"
        try:
            cursor.execute(sql, (idFicha,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao remover ficha: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)