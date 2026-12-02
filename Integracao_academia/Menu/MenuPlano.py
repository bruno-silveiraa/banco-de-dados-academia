from Entrada.Entrada import mostrar, ler_int, ler_float, ler_novo, confirmar, executar_menu
from Tabelas.Plano import Plano
from TabelasDAO.PlanoDAO import PlanoDAO


class MenuPlano:
    MENU = """
---------- PLANOS ----------
 1 - Listar todos os planos
 2 - Buscar plano por nome
 3 - Inserir plano
 4 - Atualizar plano (por id)
 5 - Reajustar todos os planos (sem filtro)
 6 - Remover plano (por id)
 7 - Custo anual de um plano (function)
 0 - Voltar
----------------------------"""

    def __init__(self):
        self.dao = PlanoDAO()
        self.acoes = {
            "1": self.listar,
            "2": self.buscar,
            "3": self.inserir,
            "4": self.atualizar,
            "5": self.reajustar_todos,
            "6": self.remover,
            "7": self.valor_anual,
        }

    def executar(self):
        executar_menu(self.MENU, self.acoes)

    def listar(self):
        mostrar("Planos:", self.dao.listar())

    def buscar(self):
        nome = input("Nome (ou parte do nome): ")
        mostrar(f"Planos com '{nome}' no nome:", self.dao.buscar_por_nome(nome))

    def inserir(self):
        plano = Plano(
            input("Nome: "),
            ler_float("Valor: "),
            input("Duracao: "),
            ler_int("Planocol: "),
        )
        novo_id = self.dao.inserir(plano)
        if novo_id:
            print(f"Plano inserido com id {novo_id}.")

    def atualizar(self):
        plano = self.dao.buscar_por_id(ler_int("Id do plano: "))
        if plano is None:
            print("Plano nao encontrado.")
            return
        print("Enter mantem o valor atual.")
        plano.nome = ler_novo("Nome", plano.nome)
        plano.valor = float(ler_novo("Valor", plano.valor))
        plano.duracao = ler_novo("Duracao", plano.duracao)
        plano.planocol = int(ler_novo("Planocol", plano.planocol))
        print("Plano atualizado." if self.dao.atualizar(plano) else "Nada foi alterado.")

    def reajustar_todos(self):
        # UPDATE SEM filtro: altera o valor de TODOS os planos
        percentual = ler_float("Percentual de reajuste (ex.: 10 = +10%): ")
        if confirmar(f"Isso altera TODOS os planos em {percentual}%. Confirma?"):
            print(f"{self.dao.reajustar_todos(percentual)} plano(s) reajustado(s).")

    def remover(self):
        plano = self.dao.buscar_por_id(ler_int("Id do plano: "))
        if plano is None:
            print("Plano nao encontrado.")
        elif confirmar(f"Remover o plano {plano.nome}?"):
            print("Plano removido." if self.dao.remover(plano.idPlano) else "Plano nao removido.")

    def valor_anual(self):
        id_plano = ler_int("Id do plano: ")
        valor = self.dao.valor_anual(id_plano)
        print("Plano nao encontrado." if valor is None else f"Custo anual: R$ {valor}")