from mysql.connector import Error
from TabelasDAO.ConnectionDAO import get_connection, close_connection
from Tabelas.Plano import Plano


class PlanoDAO:

    def inserir(self, plano):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "INSERT INTO Plano (nome, valor, duracao, planocol) VALUES (%s, %s, %s, %s)"
        try:
            cursor.execute(sql, (plano.nome, plano.valor, plano.duracao, plano.planocol))
            conn.commit()
            plano.idPlano = cursor.lastrowid
            return plano.idPlano
        except Error as e:
            print(f"Erro ao inserir plano: {e}")
            conn.rollback()
            return None
        finally:
            close_connection(conn, cursor)

    def listar(self):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = "SELECT idPlano, nome, valor, duracao, planocol FROM Plano ORDER BY idPlano"
        try:
            cursor.execute(sql)
            return [Plano(nome, valor, duracao, planocol, idPlano)
                    for (idPlano, nome, valor, duracao, planocol) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao listar planos: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def buscar_por_id(self, idPlano):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "SELECT idPlano, nome, valor, duracao, planocol FROM Plano WHERE idPlano = %s"
        try:
            cursor.execute(sql, (idPlano,))
            linha = cursor.fetchone()
            if linha is None:
                return None
            idPlano, nome, valor, duracao, planocol = linha
            return Plano(nome, valor, duracao, planocol, idPlano)
        except Error as e:
            print(f"Erro ao buscar plano: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def atualizar(self, plano):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "UPDATE Plano SET nome = %s, valor = %s, duracao = %s, planocol = %s WHERE idPlano = %s"
        try:
            cursor.execute(sql, (plano.nome, plano.valor, plano.duracao, plano.planocol, plano.idPlano))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            print(f"Erro ao atualizar plano: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def remover(self, idPlano):
        conn = get_connection()
        if conn is None:
            return False
        cursor = conn.cursor()
        sql = "DELETE FROM Plano WHERE idPlano = %s"
        try:
            cursor.execute(sql, (idPlano,))
            conn.commit()
            return cursor.rowcount > 0
        except Error as e:
            # Falha se ainda existir aluno usando este plano (FK)
            print(f"Erro ao remover plano: {e}")
            conn.rollback()
            return False
        finally:
            close_connection(conn, cursor)

    def valor_anual(self, idPlano):
        conn = get_connection()
        if conn is None:
            return None
        cursor = conn.cursor()
        sql = "SELECT Calcular_Valor_Anual_Plano(idPlano, valor) FROM Plano WHERE idPlano = %s"
        try:
            cursor.execute(sql, (idPlano,))
            linha = cursor.fetchone()
            return linha[0] if linha else None
        except Error as e:
            print(f"Erro ao calcular valor anual: {e}")
            return None
        finally:
            close_connection(conn, cursor)

    def buscar_por_nome(self, nome):
        conn = get_connection()
        if conn is None:
            return []
        cursor = conn.cursor()
        sql = ("SELECT idPlano, nome, valor, duracao, planocol "
               "FROM Plano WHERE nome LIKE %s ORDER BY nome")
        try:
            cursor.execute(sql, (f"%{nome}%",))
            return [Plano(n, valor, duracao, planocol, idPlano)
                    for (idPlano, n, valor, duracao, planocol) in cursor.fetchall()]
        except Error as e:
            print(f"Erro ao buscar plano: {e}")
            return []
        finally:
            close_connection(conn, cursor)

    def reajustar_todos(self, percentual):
        from decimal import Decimal
        taxa = Decimal(str(percentual))
        if not taxa.is_finite() or taxa <= -100:
            print("Percentual invalido: deve ser maior que -100%.")
            return 0
        conn = get_connection()
        if conn is None:
            return 0
        cursor = conn.cursor()
        try:
            # UPDATE sem WHERE, confirmado previamente no menu.
            cursor.execute("UPDATE Plano SET valor = ROUND(valor * (1 + %s / 100), 2)", (taxa,))
            total = cursor.rowcount
            conn.commit()
            return total
        except Error as e:
            print(f"Erro ao reajustar planos: {e}")
            conn.rollback()
            return 0
        finally:
            close_connection(conn, cursor)
