from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection
from Tabelas.Professor import Professor


class ProfessorDAO:

    def inserir(self, professor):
        conn = get_connection() #Abre conexao com o banco de dados
        if conn is None:
            return None
        cursor = conn.cursor() #Criando o cursor a partir da conexao
        sql = ("INSERT INTO Professor (nome, cpf, especialidade, idSupervisor) "
               "VALUES (%s, %s, %s, %s)")
        try:
            cursor.execute(sql, (professor.nome, professor.cpf,
                                 professor.especialidade, professor.idSupervisor)) #Comando SQL
            conn.commit()
            professor.idProfessor = cursor.lastrowid #id gerado pelo auto_incremment
            return professor.idProfessor
        except Error as e:
            print(f"Erro ao inserir professor: {e}")
            conn.rollback()
            return None
        finally:
            close_connection(conn, cursor)

    def listar(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idProfessor, nome, cpf, especialidade, idSupervisor "
               "FROM Professor ORDER BY idProfessor")
        try:
            cursor.execute(sql)
            return [Professor(nome, cpf, esp, idSup, idProf)
                    for (idProf, nome, cpf, esp, idSup) in cursor.fetchall()] #Comando SQL mais exibicao
        except Error as e:
            print(f"Erro ao listar professores: {e}")
            return []
        finally:
            close_connection(conn, cursor) #Fechamento do cursor

    def buscar_por_id(self, idProfessor):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = ("SELECT idProfessor, nome, cpf, especialidade, idSupervisor "
               "FROM Professor WHERE idProfessor = %s")
        try:
            cursor.execute(sql, (idProfessor,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            idProf, nome, cpf, esp, idSup = linha
            return Professor(nome, cpf, esp, idSup, idProf)
        except Error as e:
            print(f"Erro ao buscar professor: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def listar_supervisionados(self, idSupervisor):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idProfessor, nome, cpf, especialidade, idSupervisor "
               "FROM Professor WHERE idSupervisor = %s ORDER BY nome")
        try:
            cursor.execute(sql, (idSupervisor,))
            return [Professor(nome, cpf, esp, idSup, idProf)
                    for (idProf, nome, cpf, esp, idSup) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar supervisionados: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def atualizar(self, professor):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = ("UPDATE Professor SET nome = %s, cpf = %s, especialidade = %s, "
               "idSupervisor = %s WHERE idProfessor = %s")
        try:
            cursor.execute(sql, (professor.nome, professor.cpf, professor.especialidade,
                                 professor.idSupervisor, professor.idProfessor)) #Mudanca ainda pendente
            conn.commit() #COnfirma a mudanca
            return cursor.rowcount > 0 #Quantas linha o Update atualizou, se for maior que zero, quer dizer que atualizou
        except Error as e:
            print(f"Erro ao atualizar professor: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def promover(self, idProfessor):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        try:
            cursor.callproc("Promover_Professor", (idProfessor,)) #Chamada da procedure criada,ainda pendente
            conn.commit() #Confirma e grava no banco o que foi feito
            return True #Retorna verdade se tiver dado certo
        except Error as e:
            print(f"Erro ao promover professor: {e}")
            conn.rollback() #Se der erro, volta  a ser o banco antes do commit
            return False
        finally:
            close_connection(conn, cursor)

    def remover(self, idProfessor):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "DELETE FROM Professor WHERE idProfessor = %s"
        try:
            cursor.execute(sql, (idProfessor,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            # Falha se o professor tiver treinos ou supervisionar alguem (FK)
            print(f"Erro ao remover professor: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)