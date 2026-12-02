from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection
from Tabelas.Aluno import Aluno


class AlunoDAO:

    def inserir(self, aluno):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = ("INSERT INTO Aluno (nome, cpf, dataNascimento, telefone, idPlano) "
               "VALUES (%s, %s, %s, %s, %s)")
        try:
            cursor.execute(sql, (aluno.nome, aluno.cpf, aluno.dataNascimento,
                                 aluno.telefone, aluno.idPlano))
            conn.commit()
            aluno.idAluno = cursor.lastrowid
            return aluno.idAluno
        except Error as e:
            print(f"Erro ao inserir aluno: {e}")
            conn.rollback()
            return None
        finally:
            close_connection(conn, cursor)

    def listar(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idAluno, nome, cpf, dataNascimento, telefone, idPlano "
               "FROM Aluno ORDER BY idAluno")
        try:
            cursor.execute(sql)
            return [Aluno(nome, cpf, dataNasc, tel, idPlano, idAluno)
                    for (idAluno, nome, cpf, dataNasc, tel, idPlano) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar alunos: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def buscar_por_id(self, idAluno):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = ("SELECT idAluno, nome, cpf, dataNascimento, telefone, idPlano "
               "FROM Aluno WHERE idAluno = %s")
        try:
            cursor.execute(sql, (idAluno,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            idAluno, nome, cpf, dataNasc, tel, idPlano = linha
            return Aluno(nome, cpf, dataNasc, tel, idPlano, idAluno)
        except Error as e:
            print(f"Erro ao buscar aluno: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def buscar_por_nome(self, nome):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idAluno, nome, cpf, dataNascimento, telefone, idPlano "
               "FROM Aluno WHERE nome LIKE %s ORDER BY nome")
        try:
            cursor.execute(sql, (f"%{nome}%",))
            return [Aluno(n, cpf, dataNasc, tel, idPlano, idAluno)
                    for (idAluno, n, cpf, dataNasc, tel, idPlano) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao buscar aluno por nome: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def atualizar(self, aluno):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = ("UPDATE Aluno SET nome = %s, cpf = %s, dataNascimento = %s, "
               "telefone = %s, idPlano = %s WHERE idAluno = %s")
        try:
            cursor.execute(sql, (aluno.nome, aluno.cpf, aluno.dataNascimento,
                                 aluno.telefone, aluno.idPlano, aluno.idAluno))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao atualizar aluno: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def remover(self, idAluno):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "DELETE FROM Aluno WHERE idAluno = %s"
        try:
            cursor.execute(sql, (idAluno,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            # O trigger Impedir_Exclusao_Aluno bloqueia se o aluno tiver ficha de treino
            print(f"Erro ao remover aluno: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def contar(self):
        conn = get_connection()
        if conn is None:
            return 0
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT Contar_Alunos()")
            return cursor.fetchone()[0]
        except Error as e:
            print(f"Erro ao contar alunos: {e}")
            return 0
        finally:
            close_connection(conn, cursor)

    def listar_com_plano(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT idAluno, nome_aluno, nome_plano, valor_plano FROM View_Alunos_Planos")
            return cursor.fetchall()
        except Error as e:
            print(f"Erro ao listar alunos com plano: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def cancelar_matricula(self, idAluno):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        try:
            cursor.callproc("Cancelar_Matricula", (idAluno,))
            conn.commit()
            return True
        except Error as e:
            print(f"Erro ao cancelar matricula: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)
